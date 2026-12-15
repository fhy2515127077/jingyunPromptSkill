#!/usr/bin/env python3
"""Build/check a frame-based 28-shot plan. Python standard library only.

No network calls, audio synthesis, or Muse requests. Speech-rate estimates are
planning hints; they are not measurements of a recording.
"""
import argparse
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

PROFILE = Path(__file__).resolve().parents[1] / "assets" / "timing-profile.json"


def nearest(value):
    """Round a nonnegative Fraction to the nearest integer; halves round up."""
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)


def build(duration=None, fps=30):
    if fps <= 0:
        raise ValueError("fps必须为正整数")
    source = json.loads(PROFILE.read_text(encoding="utf-8"))
    seconds = Fraction(duration) if duration is not None else Fraction(source["source_frames"], source["source_fps"])
    if seconds <= 0:
        raise ValueError("时长必须大于0")
    total = nearest(seconds * fps)
    if total < 28:
        raise ValueError("总帧数不足以容纳28个独立镜头")

    def scale(frame):
        return nearest(Fraction(frame * total, source["source_frames"]))

    def stamp(start, end):
        return {
            "start_frame": start, "end_frame": end,
            "start": f"{start / fps:.2f}", "end": f"{end / fps:.2f}",
            "duration": f"{(end - start) / fps:.2f}",
        }

    def segments(key):
        return [
            {k: v for k, v in item.items() if k not in ("start_frame", "end_frame")}
            | stamp(scale(item["start_frame"]), scale(item["end_frame"]))
            for item in source[key]
        ]

    shots = []
    for index, (start, end) in enumerate(zip(source["boundaries"], source["boundaries"][1:])):
        shots.append({
            "id": index + 1,
            "role": source["roles"][index],
            "narration_id": source["narration_by_shot"][index],
        } | stamp(scale(start), scale(end)))
    narration = segments("narration")
    for item in narration:
        available = (item["end_frame"] - item["start_frame"]) / fps
        item["suggested_max_english_words_at_140wpm"] = math.floor(available * 140 / 60)
    return {
        "schema_version": 1, "fps": fps, "total_frames": total,
        "duration": f"{total / fps:.2f}",
        "basis": "integer frames; half-open intervals; displayed seconds rounded to 2 decimals",
        "shots": shots, "acts": segments("acts"), "narration": narration,
        "music": segments("music"),
        "music_harmonics_frame": scale(source["music_harmonics_frame"]),
        "titles": [
            {"name": "片头"} | stamp(0, shots[1]["end_frame"]),
            {"name": "片尾"} | stamp(shots[-1]["start_frame"], total),
        ],
    }


def check(plan):
    errors, warnings = [], []
    fps, total = plan.get("fps"), plan.get("total_frames")
    if type(fps) is not int or fps <= 0 or type(total) is not int or total <= 0:
        return ["fps和total_frames必须为正整数"], []

    def span(item, label):
        a, b = item.get("start_frame"), item.get("end_frame")
        if type(a) is not int or type(b) is not int or not 0 <= a < b <= total:
            errors.append(f"{label}的帧区间无效")
            return None
        for key, expected in (("start", a / fps), ("end", b / fps), ("duration", (b - a) / fps)):
            if key in item:
                try:
                    if f"{float(item[key]):.2f}" != f"{expected:.2f}":
                        errors.append(f"{label}的{key}与帧数不符")
                except (ValueError, TypeError):
                    errors.append(f"{label}的{key}不是秒数")
        return a, b

    def sequence(key, expected_count):
        items = plan.get(key, [])
        if not isinstance(items, list):
            errors.append(f"{key}必须为数组")
            return []
        if len(items) != expected_count:
            errors.append(f"{key}必须有{expected_count}项")
        cursor = 0
        for i, item in enumerate(items, 1):
            bounds = span(item, f"{key}[{i}]")
            if bounds:
                if bounds[0] != cursor:
                    errors.append(f"{key}[{i}]前存在空隙或重叠")
                cursor = bounds[1]
        if cursor != total:
            errors.append(f"{key}未覆盖完整片长")
        return items

    shots = sequence("shots", 28)
    acts = sequence("acts", 3)
    sequence("music", 6)
    for i, shot in enumerate(shots, 1):
        if shot.get("id") != i:
            errors.append("镜号必须按1–28连续")
    if len(shots) == 28 and len(acts) == 3:
        for act, first, last in zip(acts, (0, 13, 24), (12, 23, 27)):
            if (act.get("start_frame"), act.get("end_frame")) != (
                shots[first].get("start_frame"), shots[last].get("end_frame")
            ):
                errors.append("三幕边界必须匹配1–13、14–24、25–28镜")
    narration = plan.get("narration", [])
    order = [1, 6, 7, 2, 3, 4, 5, 8]
    if [item.get("id") for item in narration] != order:
        errors.append("旁白播放顺序必须为1→6→7→2→3→4→5→8")
    previous_end = 0
    for item in narration:
        bounds = span(item, f"旁白{item.get('id')}")
        if not bounds:
            continue
        a, b = bounds
        if a < previous_end:
            errors.append("旁白窗口重叠或乱序")
        previous_end = b
        for shot in shots:
            sa, sb = shot.get("start_frame"), shot.get("end_frame")
            if type(sa) is not int or type(sb) is not int:
                continue
            if max(a, sa) < min(b, sb) and shot.get("narration_id") != item.get("id"):
                errors.append(f"旁白{item.get('id')}侵入静默镜头或其他句的镜{shot.get('id')}")
        text = item.get("text_en", "")
        if text:
            words = len(re.findall(r"[A-Za-z]+(?:['’-][A-Za-z]+)*", text))
            rate = words * 60 * fps / (b - a)
            if rate > 140:
                warnings.append(f"旁白{item['id']}约{rate:.0f}词/分钟，高于从容语速预算；须实录确认或处理冲突")
    if len(shots) == 28:
        for shot in shots:
            if shot.get("id") in (3, 7, 11, 12, 13, 28) and shot.get("narration_id") is not None:
                errors.append(f"镜{shot['id']}应保持无旁白")
            nid = shot.get("narration_id")
            if nid is not None and not any(
                n.get("id") == nid
                and type(n.get("start_frame")) is int and type(n.get("end_frame")) is int
                and type(shot.get("start_frame")) is int and type(shot.get("end_frame")) is int
                and max(n["start_frame"], shot["start_frame"]) < min(n["end_frame"], shot["end_frame"])
                for n in narration
            ):
                errors.append(f"镜{shot.get('id')}的旁白标记没有对应发声窗口")
    titles = plan.get("titles", [])
    if len(titles) != 2:
        errors.append("必须有片头和片尾两段标题")
    for item in titles:
        span(item, item.get("name", "标题"))
    harmonics = plan.get("music_harmonics_frame")
    if type(harmonics) is not int or not 0 <= harmonics < total:
        errors.append("弦乐泛音入点无效")
    if "duration" in plan and str(plan["duration"]) != f"{total / fps:.2f}":
        errors.append("总长显示值与总帧数不一致")
    return list(dict.fromkeys(errors)), list(dict.fromkeys(warnings))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--duration", help="目标秒数；默认1810/30秒，严格60秒传60")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--output", type=Path, help="写入JSON计划；不传则打印")
    parser.add_argument("--check", type=Path, help="检查已有JSON计划，允许各句添加text_en")
    args = parser.parse_args()
    try:
        if args.check and (args.duration is not None or args.output):
            parser.error("--check不能和--duration或--output一起使用")
        plan = json.loads(args.check.read_text(encoding="utf-8-sig")) if args.check else build(args.duration, args.fps)
        errors, warnings = check(plan)
        for warning in warnings:
            print("WARNING: " + warning, file=sys.stderr)
        if errors:
            for error in errors:
                print("ERROR: " + error, file=sys.stderr)
            return 1
        if args.check:
            print(f"PASS: {len(plan['shots'])}镜，{plan['total_frames']}帧，{plan['duration']}秒；此检查不包含实际录音或画面核实。")
        else:
            content = json.dumps(plan, ensure_ascii=False, indent=2) + "\n"
            if args.output:
                args.output.parent.mkdir(parents=True, exist_ok=True)
                args.output.write_text(content, encoding="utf-8")
                print(f"已保存：{args.output}")
            else:
                print(content, end="")
        return 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
