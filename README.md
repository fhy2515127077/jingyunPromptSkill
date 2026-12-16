![Jingyun · Prompt & Skill Library](docs/banner.svg)

<p align="center"><a href="prompts/README.md"><b>浏览提示词</b></a>　 · 　<a href="https://github.com/fhy2515127077/jingyunPromptSkill/releases/latest"><b>按需下载</b></a>　 · 　<a href="https://github.com/fhy2515127077/jingyunPromptSkill/archive/refs/heads/main.zip"><b>下载全库</b></a></p>

# Jingyun 的影像创作库

这里收录我做 AI 影像时用的 Skill 和提示词。想先试效果，可以从示例里复制一段。需要反复换题材、保持同一套分镜节奏，就下载对应的 Skill。

| 分类 | Skill 源码 | 能拿到什么 | 提示词示例 | 下载 |
| :-- | :-- | :-- | :-- | :--: |
| 视觉 | [**电影感 CG**](skills/visual/cg-cinematic-prompts/SKILL.md) | 同一角色的多景别 MJ 提示词 | [沙海孤灯](prompts/visual/cg-cinematic-prompts.md) | [ZIP](https://github.com/fhy2515127077/jingyunPromptSkill/releases/latest/download/cg-cinematic-prompts.zip) |
| 视觉 | [**白膜九宫格**](skills/visual/storyboard-nine-whitebox/SKILL.md) | P01–P09 白膜分镜板提示词 | [末班车的纸飞机](prompts/visual/storyboard-nine-whitebox.md) | [ZIP](https://github.com/fhy2515127077/jingyunPromptSkill/releases/latest/download/storyboard-nine-whitebox.zip) |
| 视觉 | [**工业设计作品集**](skills/visual/industrial-portfolio-production/SKILL.md) | 从产品图和设计说明到多页 PDF、总览和手机长图 | [多设备遥控器与折叠露营灯](prompts/visual/industrial-portfolio-production.md) | [ZIP](https://raw.githubusercontent.com/fhy2515127077/jingyunPromptSkill/main/downloads/industrial-portfolio-production.zip) |
| 视频 | [**高燃打斗**](skills/video/388-dadou-prompt-gen/SKILL.md) | 30 秒双人 CG 对决与同步音效 | [镜湖交锋](prompts/video/388-dadou-prompt-gen.md) | [ZIP](https://github.com/fhy2515127077/jingyunPromptSkill/releases/latest/download/388-dadou-prompt-gen.zip) |
| 视频 | [**Muse 城市宣传片**](skills/video/muse-60s-film-script/SKILL.md) | 28 镜制作脚本、双语旁白与配乐 | [长沙 · 江风里，烟火正浓](prompts/video/muse-60s-film-script.md) | [ZIP](https://github.com/fhy2515127077/jingyunPromptSkill/releases/latest/download/muse-60s-film-script.zip) |
| 动效 | [**Opus 5.5 复现**](skills/motion/code-video-style-prompt/SKILL.md) | 61 秒纯代码卡点视频制作提示词 | [一张车票的旅行](prompts/motion/code-video-style-prompt.md) | [ZIP](https://github.com/fhy2515127077/jingyunPromptSkill/releases/latest/download/code-video-style-prompt.zip) |
| 剪辑 | [**剪映 AI 短视频**](skills/editing/jianying-ai-video/SKILL.md) | 双标题、口播、素材对位与剪映流程 | [把一次操作剪成教程](prompts/editing/jianying-ai-video.md) | [ZIP](https://github.com/fhy2515127077/jingyunPromptSkill/releases/latest/download/jianying-ai-video.zip) |

## 从一条提示词开始

```text
用 $muse-60s-film-script，写一版《长沙 CHANGSHA · 江风里，烟火正浓》。
清晨从湘江开始，傍晚跟着一碗米粉走进街巷，夜里回到杜甫江阁。
按 28 镜和 8 句双语旁白编排，最后 2.5 秒只留江声和片尾标题。
```

对照 [西藏完整制作脚本](skills/video/muse-60s-film-script/references/tibet-source.md)，可以看到每句旁白怎样跨镜头，音乐在哪一拍收住。想改成另一座城市，先换掉地标、当地人的动作和结尾画面。

## 使用方式

1. **直接复制**　打开[提示词库](prompts/README.md)，复制「可直接复制」里的文字。普通对话中也能用。如需完整模板规则，附上对应 Skill 及其参考文件。
2. **长期使用**　点击表格中的 ZIP，解压后把含 `SKILL.md` 的整个文件夹放入工具读取技能的位置，例如项目的 `.agents/skills/`。保留子目录，重新打开会话，用 `$目录名` 调用。
3. **接入制作**　Muse 和 Opus 5.5 两套模板附带 Python 时间线工具。剪映流程需要本地剪映、素材和相应音色，详见[执行说明](skills/editing/jianying-ai-video/references/jianying.md)。

<details>
<summary><strong>在仓库根目录生成时间表</strong></summary>

两个脚本都只用 Python 3 标准库。第一条按原模板排 60.33 秒，第二条严格排满 60 秒，第三条按 120 BPM 排 61 秒。

```sh
python skills/video/muse-60s-film-script/scripts/timeline.py --output muse.json
python skills/video/muse-60s-film-script/scripts/timeline.py --duration 60 --output muse-60.json
python skills/motion/code-video-style-prompt/scripts/timeline.py --out opus.json
```

</details>

## 组合使用

- **短片预演**　先用白膜九宫格确认人物位置，再把选中的构图交给电影感 CG，最后用高燃打斗细化运动和声音。打斗采用 0928 的公开镜头版，附 [74 个奇幻特效镜头](skills/video/388-dadou-prompt-gen/references/effects.md)。
- **产品演示**　用 Opus 5.5 模板写纯代码动效制作提示词。完成渲染后，把录屏和讲解稿交给剪映流程，按[版式参考](skills/editing/jianying-ai-video/references/layout-reference.png)排版。

---

[Skill 源码](skills/) · [提示词](prompts/) · [MIT 许可](LICENSE) · [思源黑体授权说明](skills/editing/jianying-ai-video/assets/NOTICE.txt)
