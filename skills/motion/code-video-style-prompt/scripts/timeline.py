#!/usr/bin/env python3
"""Produce one shared, frame-quantized editing/audio schedule; stdlib only."""

import argparse
import json
from fractions import Fraction
from pathlib import Path


def round_half_up(value):
    """Round a nonnegative rational to an integer, with half frames going up."""
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)


def make_timeline(fps=30, bpm=Fraction(120), rounds=11, sample_rate=48000):
    bpm = Fraction(str(bpm))
    if fps <= 0 or not isinstance(fps, int):
        raise ValueError("fps must be a positive integer")
    if bpm <= 0:
        raise ValueError("bpm must be positive")
    if rounds <= 0 or not isinstance(rounds, int):
        raise ValueError("rounds must be a positive integer")
    if sample_rate <= 0 or not isinstance(sample_rate, int):
        raise ValueError("sample_rate must be a positive integer")

    seconds_per_beat = Fraction(60) / bpm
    beat_cursor = Fraction(0)
    clips = []
    events = []

    def add(name, kind, beats, round_number=None):
        nonlocal beat_cursor
        end_beat = beat_cursor + beats
        start_frame = round_half_up(beat_cursor * seconds_per_beat * fps)
        end_frame = round_half_up(end_beat * seconds_per_beat * fps)
        if end_frame <= start_frame:
            raise ValueError("A clip rounds to zero frames; increase fps or reduce bpm")
        clip = {
            "id": name,
            "kind": kind,
            "start_frame": start_frame,
            "end_frame_exclusive": end_frame,
            "frames": end_frame - start_frame,
            "start_seconds": float(Fraction(start_frame, fps)),
            "end_seconds": float(Fraction(end_frame, fps)),
            "start_sample": round_half_up(Fraction(start_frame * sample_rate, fps)),
            "end_sample_exclusive": round_half_up(
                Fraction(end_frame * sample_rate, fps)
            ),
            "ideal_start_beat": str(beat_cursor),
            "ideal_duration_beats": str(beats),
        }
        if round_number is not None:
            clip["round"] = round_number
        clips.append(clip)
        if kind in ("card", "showcase", "flash"):
            events.append({
                "clip": name,
                "event": {
                    "card": "card_first_impact",
                    "showcase": "showcase_drop",
                    "flash": "flash_cut",
                }[kind],
                "frame": start_frame,
                "sample": clip["start_sample"],
            })
        if kind == "card":
            second_frame = round_half_up(
                (beat_cursor + 1) * seconds_per_beat * fps
            )
            events.append({
                "clip": name,
                "event": "card_keyword_impact",
                "frame": second_frame,
                "sample": round_half_up(
                    Fraction(second_frame * sample_rate, fps)
                ),
            })
        beat_cursor = end_beat

    add("opening", "opening", Fraction(16))
    for number in range(1, rounds + 1):
        add(f"card-{number:02}", "card", Fraction(2), number)
        add(f"showcase-{number:02}", "showcase", Fraction(6), number)
    add("more-card", "bridge", Fraction(2))
    for number in range(1, 9):
        add(f"flash-{number:02}", "flash", Fraction(1, 2))
    add("ending", "ending", Fraction(12))

    return {
        "fps": fps,
        "bpm": str(bpm),
        "sample_rate": sample_rate,
        "rounds": rounds,
        "style_count": rounds + 8,
        "total_beats": str(beat_cursor),
        "ideal_duration_seconds": str(beat_cursor * seconds_per_beat),
        "total_frames": clips[-1]["end_frame_exclusive"],
        "duration_seconds": clips[-1]["end_seconds"],
        "total_audio_samples": clips[-1]["end_sample_exclusive"],
        "frame_interval": "[start_frame, end_frame_exclusive)",
        "rounding": "nearest integer frame, half up; audio follows actual frames",
        "clips": clips,
        "events": events,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--bpm", type=Fraction, default=Fraction(120))
    parser.add_argument("--rounds", type=int, default=11)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    try:
        result = make_timeline(args.fps, args.bpm, args.rounds)
    except ValueError as error:
        parser.error(str(error))
    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
        print(f"Saved {result['total_frames']} frames to {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
