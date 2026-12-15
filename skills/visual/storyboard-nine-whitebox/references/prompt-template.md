# 完整生图提示词模板

每次生成提示词时读取。将双花括号内容全部替换成当前场景事实；括号内编辑说明不进入最终输出。未提供参考图时删除 REFERENCES 整节；无特效时写明无须效果；不要留下任选分支。

中文或其他语言输出时可以翻译正文，保留清晰的 P01–P09 编号。默认英文短标签，用户指定文字按原文保留。

```text
Create ONE cinematic white-clay 3D previs storyboard sheet for this scene: {{scene premise, visible objective, and final state}}.
The sheet contains exactly NINE frozen shots in a 3-column by 3-row grid, read left to right and top to bottom. Do not render bracketed instruction headings as visible text.

[HEADER]
Place a restrained production-board header above the grid, outside all panels. Render exactly these two lines:
"{{short title}}"
"{{short scene-specific subtitle}}"
No other header text. Keep typography and thin graphic rules outside the images.

[BOARD]
Overall sheet canvas: 16:9 landscape.
Exactly 3 columns x 3 rows, nine equal-sized panels, in this order:
P01, P02, P03
P04, P05, P06
P07, P08, P09.
Every image panel is a strict 16:9 landscape rectangle, width-to-height ratio 16/9 (approximately 1.778), identical across all nine shots.
Use narrow, uniform gutters. Put the header and each short panel label outside the image rectangles.
Scale the entire grid down enough to fit the header and labels inside the overall canvas; retain generous side margins as needed. Never stretch or crop individual panels to fill leftover space.
Panel label format: P## / short shot tag / short beat name.
Render each panel's exact label from the BEATS entry. Exactly one panel per entry; no inset, split panel, empty cell, or tenth shot.

[STYLE]
Bright clay-model 3D previs, matte untextured white and light warm gray, light background, high-key neutral viewport lighting, soft shadows, gentle ambient occlusion.
Unfinished but spatially convincing blockout geometry. Readable poses, contacts, silhouette separation, depth and geography take priority over surface detail.
{{subject-specific geometry: blank human mannequins if present, appropriate animal/product/vehicle/architecture forms if present}}
{{locked silhouette and pale-value signatures for every recurring subject}}
{{effect instructions grounded in actual story, or "No decorative effects or motion trails are needed."}}
No photoreal skin, facial likeness, saturated colors, detailed textures, metallic finish, line-art treatment, polished visual effects, or finished illustration.

[SUBJECTS AND OBJECTS]
{{C1, C2...: stable identity, body/structure silhouette, large wardrobe masses if relevant}}
{{O1, O2...: only plot-relevant objects, exact physical counts, shape, initial location and ownership}}
Subject and object IDs are instruction references only, never printed in the image.

[REFERENCES]
{{actual supplied reference identifier → one defined subject or environment; exactly what is borrowed; layout and other subjects remain controlled by this prompt}}

[CONTINUITY]
{{fixed location geometry and 2–4 landmarks, or separate geography for explicitly different scenes}}
{{initial subject placements, movement direction, eyelines and axis convention; specify any motivated axis change}}
Keep recurring identities and object shapes consistent. Update positions, ownership and physical states only through the stated story progression.
Each panel is one frozen instant, with one current pose or state per subject. No before/after copies, sequential gestures within one panel, duplicate subjects or ghost bodies.
Per-panel visibility below governs actual on-screen counts. A cropped hand or an off-screen subject does not require an additional full body in the frame.
{{any scene-specific state that must persist, such as opened latch, transferred object or removed barrier}}

[TEXT AND EXCLUSIONS]
Visible text is limited to the two header lines and the nine exact panel labels, all outside the image rectangles.
Inside image panels: no writing, labels, arrows, icons, callouts or annotations.
No logos, watermarks, overlays, decorative UI, extra panels or storyboard-within-storyboard.
No unexplained extra characters, disappearing key objects, accidental object duplication, or effects resembling floating props.

[BEATS]
P01 / {{short shot tag}} / {{short beat name}}: {{camera position and angle; shot size; screen placement; one concrete current state; relevant object/contact; geographical anchor if needed}}. Visible subjects: {{exact identities and count, including whether full, partial or zero}}. Key objects: {{relevant on-screen objects and ownership, or none}}.
P02 / {{short shot tag}} / {{short beat name}}: {{concrete frozen shot}}. Visible subjects: {{exact identities and count}}. Key objects: {{objects/ownership or none}}.
P03 / {{short shot tag}} / {{short beat name}}: {{concrete frozen shot}}. Visible subjects: {{exact identities and count}}. Key objects: {{objects/ownership or none}}.
P04 / {{short shot tag}} / {{short beat name}}: {{concrete frozen shot}}. Visible subjects: {{exact identities and count}}. Key objects: {{objects/ownership or none}}.
P05 / {{short shot tag}} / {{short beat name}}: {{concrete frozen shot}}. Visible subjects: {{exact identities and count}}. Key objects: {{objects/ownership or none}}.
P06 / {{short shot tag}} / {{short beat name}}: {{concrete frozen shot}}. Visible subjects: {{exact identities and count}}. Key objects: {{objects/ownership or none}}.
P07 / {{short shot tag}} / {{short beat name}}: {{concrete frozen shot}}. Visible subjects: {{exact identities and count}}. Key objects: {{objects/ownership or none}}.
P08 / {{short shot tag}} / {{short beat name}}: {{concrete frozen shot}}. Visible subjects: {{exact identities and count}}. Key objects: {{objects/ownership or none}}.
P09 / {{short shot tag}} / {{short beat name}}: {{concrete frozen closing shot}}. Visible subjects: {{exact identities and count}}. Key objects: {{objects/ownership or none}}.
```

## 修改模板的条件

- **无字版**：删除 HEADER 节、所有可见格外标签要求和“two header lines”规则，替换为整张图无任何文字。BEATS 内仍使用 P01–P09 作指令索引，明确不渲染编号。
- **自定义画幅**：同时替换总画布和/或每格比例的相关句子；二者分开确认。单格方形不等于总画布必须方形，反之亦然。
- **用户明确要求可读剧情文字**：在 TEXT 中列出精确文字、所在物体和对应格号，作为格内无字规则的有限例外；其他格内仍无标注。
- **纯物品或空镜**：将“blank human mannequins”替换成实际结构规则；不自动加入人物。
- **局部特写**：写可见身体部分及其所属主体，不能要求特写同时出现其完整身体。重要道具在画外时写清画外，不硬塞进画面。
- **多地点**：每格指明地点，CONTINUITY 分别规定各地点地标；只锁住跨地点真正持续的主体和道具。
- **标题只有一行或用户提供其他格式**：依用户要求同步修改 HEADER 与 TEXT，两处数量一致。

可见格外标签和 BEATS 的编号/短标签应一致。BEATS 正文是画面指令，不是要印在画板上的说明。
