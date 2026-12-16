# 一张产品图，做一本工业设计作品集

[下载 Skill](https://raw.githubusercontent.com/fhy2515127077/jingyunPromptSkill/main/downloads/industrial-portfolio-production.zip) · [查看制作流程](../../skills/visual/industrial-portfolio-production/SKILL.md)

准备一张能看清产品轮廓的图，补充使用人群、关键功能和需要保留的结构。折叠产品可以附上展开和收起两种状态。已有渲染图、操作照片或草图也可以一起提供。

## 可直接复制

```text
请根据附图做一套 9 页横版工业设计作品集。产品是一把给航模、车模和船模玩家用的遥控器，可以在最多 4 台设备之间切换，支持自定义按键。

从玩家周末出门要带几把遥控器讲起。用一页放大面板上的四颗指示灯，画出灯位与模型的对应示例。结尾回到飞行场，展示起飞前查看灯位的动作。

保留双摇杆、灰橙色外壳和握把的比例。优先使用我提供的素材，缺少的场景和配色图再用 GPT 生图补齐。先给我看封面和指示灯页，确认后完成整册，导出 PDF、九页总览和手机长图。
```

## 调用示例

将 ZIP 解压后，把整个 `industrial-portfolio-production` 文件夹放进项目的 `.agents/skills/`，在新会话里附上产品图和设计说明。

```text
用 $industrial-portfolio-production 根据附件制作折叠露营灯作品集。用同一视角并排展示展开和收起的状态，再用帐篷里看地图、拔营时装包两个场景说明折叠设计的用途。导出横版 PDF 和手机长图。
```

补图需要可用的 GPT 生图功能。单独使用[预览脚本](../../skills/visual/industrial-portfolio-production/scripts/pdf_previews.py)时，请安装 Python、Pillow、pypdf 和 Poppler，确保命令行能找到 `pdftoppm`。在仓库根目录运行以下命令，将 `portfolio.pdf` 换成自己的文件路径。

```sh
python skills/visual/industrial-portfolio-production/scripts/pdf_previews.py portfolio.pdf --sheet overview.jpg --long mobile.jpg
```
