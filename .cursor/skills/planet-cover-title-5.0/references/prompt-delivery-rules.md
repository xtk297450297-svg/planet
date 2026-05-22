# 第六步 Prompt 与终态规则

第六步仅对第五步已确认的入围组号执行。第五步未确认前，禁止写任何英文 Prompt。

**视觉风格**：按 **`skill/planet-cover-prompt-reverse/SKILL.md`** 的风格轨道在每条选 **punch** 或 **documentary_restrained**，**同条禁止混写**互斥光色；全表 **punch 占比宜 65%–75%**。本文约束 Prompt 小节、≤400 词、画面可读字、终态 Markdown 与禁令。

## 写 Prompt 前

为本批入围组写 Prompt 前，先打开并使用：

1. **`skill/planet-cover-quantified-look/SKILL.md`**（`Quantified look` 量化；**不得**据此编写按条目外分列的 look 归纳表）。
2. **`skill/planet-cover-platform-rules/SKILL.md`**（画幅、两元可读字、图内中文 **≤12 汉字标点不计**、气质与 `lane`、竖版等硬规则；**移动端控件避让**等软建议见该子技能末尾「移动端预览」段）。
3. 当前行为 `脸·主持参考` 时，优先打开 `ip-host-face-turnaround.png`，把人物特征写成可执行英文描述；图片缺失时使用本文的文字人设兜底，并在交付中提示用户补图。

须在写光色时 **对照** `skill/planet-cover-quantified-look/SKILL.md` 的区间与禁令，**禁止**仅凭记忆乱写；英文 Prompt 的结构与措辞以本文为准。禁止把文件名当作主画面指令。

## 第六步禁止事项

- **禁止**编写、附录或复述 **「多条共用 look 批量归纳表」「同一套 look 只写一次再套写全批」** 等交付块。
- **禁止**在终态表前单独输出 **「分发侧适配归纳」** 章节；每条 Prompt 的 **`Quantified look`** 须 **在该条内独立写全**。

## 英文字数

- **每条英文 Prompt ≤400 英文词**；以 **必备小节齐全**、**选题可执行细节写全** 为准（拼贴分层、字效材质、调色意图、去 AI 味、**lane 与光色一致**、可读字等该写尽写）。
- 仍须避免 **无信息增密**：禁止为用长度堆砌同义形容词、重复段落；不得省略 `Typography`、`Quantified look`、`Negative`、`Constraints` 等硬性小节。
- 可合并 `Style & Lighting`，但语义上仍须覆盖 Style 和 Lighting。
- 若 400 词内难以容纳复杂拼贴，优先压缩背景形容词和 **跨条重复** 的共性描写，保留 Subject、Composition、Typography、Quantified look、Constraints、Negative 的可执行信息。

## 与参考成品差距的补强（拼贴 / 字效 / 调色 / 「AI 味」）

下列四类对应「单条文生图 vs 文件夹参考终稿」的常见落差，第六步在相应小节写入对应英文指令。

| # | 落差 | Prompt 写法（写在哪节） | Negative 关键词 |
|---|------|--------------------------|----------------|
| 1 | 多源素材硬拼糊成一团、主次不清、透视不统一 | `Subject`+`Composition` 用**分层 ID**：`background plate` / `panel A/B/C`（各块内容、大致占比、**硬边或窄柔边**、视觉优先级）；`Constraints` 注明 designed collage 而非假新闻 UI | `no seamless panorama merge, no single vanishing point across unrelated motifs` |
| 2 | 字效偏平、笔触/做旧/叠压做不出来 | `Typography` 加长：主标**材质**（metallic brush edge / mineral dust / paper fiber / slight emboss）、**边缘**（micro chipped ink / dry-brush tail）、**与背景关系**（multiply on mist / screen on dark band / slight occlusion by subject hair）；交付脚注可建议字与顶栏 PS/Figma 精修 | `flat vector text, uniform fill, default sans sticker` |
| 3 | 单独数字不等于参考 LUT / 模型易塑料电影感 | 每条先定 `lane=punch` 或 `lane=documentary_restrained`（见 `skill/planet-cover-prompt-reverse/SKILL.md`），**同条禁混光色**；`Style`/`Quantified look` 写 highlight rolloff (shoulder)、shadow toe、midtone separation、print contrast intent、specific complementary bias（teal shadow vs amber key）、grain / paper texture 强度区间 | `plastic HDR halos, over-sharpened micro-contrast` |
| 4 | 重复造像（千佛/多尊泥塑）人脸趋同、几何过滑 | `Subject`+`Negative` 写 per-figure variation：unique cracks, asymmetric ear length, broken crown tips, uneven pigment loss, tool marks；可改少数量特写（3–5 尊清晰）+ 余者虚焦 | `identical duplicated faces, symmetric clone rows, porcelain-smooth skin on ancient clay` |

正文 **禁止**以 `match xxx.jpg` 作为主指令；可在脚注写「后期对齐运营提供的光色样张」。

## 多素材拼贴：站外路线提示

Planet Cover Title 不绑定具体 API。**复杂多窗拼贴**类（多照片硬拼 + 字效叠压）通常 **分体生成 + PS/Figma 合成** 优于单 Prompt 一键出图；本技能仅交付 Prompt 与终态 Markdown，**不**列举具体外部模型清单（避免版本过期）。用户站外出图自行选型。

## 必备小节

每条 Prompt 必须包含：

- `Subject`
- `Style` 或 `Style & Lighting`
- `Composition`
- `Lighting` 或合并进 `Style & Lighting`
- `Color Palette`
- `Typography (on-image text)`
- `Quantified look (no filename dependency)`
- `Constraints (Planet Institute)`
- `Negative`

## Subject

- Primary narrative 对齐创意表主体；**须显式落实**该行创意表 **`画面形式`**（如 thermal pseudo-color overlay、CG cutaway、hand-inked schematic over plate photo、ultra-wide distortion 等），与实拍段落的主次关系写清，避免默认「全是纪录片航拍」。
- 脚注角度只作为景深或氛围中景，权重低于主焦点，不得引出第三块可读字。
- `脸·主持参考` 行必须描述同一主持人设：中年东亚男性、短黑发略蓬松、银灰细框矩形金属眼镜、净面、浅卡其连帽机能外套、黑圆领内搭；正面与左右侧脸三视图一致。要写明人物与地理 / 工程主体的主次关系。
- `脸·主持参考` 行 Negative 必须含：no different face, no celebrity mimicry, no extra readable third portrait。
- 非 `脸·主持参考` 行禁止出现可识别真人面孔或具体第三人 likeness。

## Typography

- **字数边界**：本条下「**≤12 汉字**，标点、空格**不计入**」**仅**约束**画面内**中文可读字（画面短文案），**不**约束第二步主标题 `T1`–`T50` 的长度；写 Prompt 时不得把主标题裁短以迎合画面短文案。
- 最终标题不必完整出现在画面内；画面内中文可读字应提炼为“画面短文案”，可来自最终标题、创意变体名、视觉锤、角度脚注或金句式表达。
- 画面短文案若出现，汉字须 **≤12**（标点、空格不计入）；优先保留最有画面钩子和传播记忆点的词组。
- 写明 `Chinese on-image text` 及必要断句；英文副标题若使用，也写明 `English line 1 / line 2`。
- 画面内只允许中文画面短文案 + 英文短译两大块可读字；不得增加 slogan、角标、水印、数据表或第三块口号。
- 可选：在 `Typography` 内使用 `skill/planet-cover-typography/SKILL.md` 的 **ZONE 空间合同**写法，便于模型理解字层位置；**仍须**满足仅两元可读字，ZONE 4 默认不生图（详见该子技能）。
- 中文主块为 primary，英文副块为 secondary。英文相对中文的 cap-height / area / opacity 通常约 40%–55%，或短边 10%–18%，须一眼区分主副。
- 中文主块 cap-height 宜约占画面短边 24%–40%（单行字高参考）；**标题块整体视觉面积/主导权**约 **45%–65%** 见 `skill/planet-cover-prompt-reverse/SKILL.md` 与 `skill/planet-cover-platform-rules/SKILL.md` §2。**不再**要求写入「中央 4:3 / 绿框几何安全区」；以 **缩略图可读** + **本条 lane 光色一致** 为准。
- 字体气质可为 brush calligraphy、running script、clerical-inspired、display serif、condensed sans、hand-lettered 等；书法系须写 ink density、dry-brush amount、stroke contrast 的区间。
- 禁止廉价营销花体、厚糊边、整行无笔变化的粗黑块、彩虹爆炸字；不强制中文或英文必须使用无衬线。

## 高亮片段

创意表【高亮片段】或本步书面指定时启用；未指定则写“无局部高亮”。

- 高亮必须来自画面短文案的连续子串：单字 1 个，或同一 primary 行内连续 2–4 字。
- 写明 exact character span、handling、scale vs neighbors、与主光 / 背景的对比关系。
- 单字约 1.25×–1.8× 邻字高；词组约 1.08×–1.22× 同邻行余字整体。
- 仅允许中文主块内一段高亮；英文副块至多 1 词，仍为 secondary。

## Composition 与标题摆位

- 禁止默认写成呆板居中水平条贴字。
- 用英文描述 title placement strategy：沿天际线 / 地形折线 / 工程结构边缘取 baseline，轻微弧排，与主体对角或速度线对位，借暗部带、雾面或亮部边缘嵌入场景。
- 块级微倾通常 ≤6°；单字微倾与字体气质上限取严。
- 写明 title block 与 subject 的相对位置、借景与层级；**禁止**在 Prompt 中写死绿框 / 中央 4:3 几何安全区（避免模型把字缩小成「框内小字幕」）。

## Quantified look

`Quantified look (no filename dependency)` 至少包含：

- aspect ratio 16:9
- key light 方位和高度
- fill ratio
- color temperature 倾向
- fog / haze 强度
- depth of field
- saturation cap：**punch 轨**用于避免塑料 HDR / 颜色溢出，**仍保持高饱和意图**；**documentary_restrained 轨**允许整体饱和度克制，但须写清 **主字与背景分离**、**非灰泥全图**
- contrast intent

可在用户可见脚注写“读图自 `references/` 下运营提供的某样张”，但 Prompt 正文不得以 “match / copy / align to xxx.jpg” 作为主指令。不得抄参考图字标，也不得生成假顶栏、信息流顶栏装饰、赞助 ticker、底部 logo row。

**每条 Prompt 须在本节独立写全**；**禁止**依赖「他条已写过的共用套路 / 批次共性」而留空或仅写「同前」。

## Constraints 与 Negative

必须覆盖：

- 无惊悚、低俗空口号和廉价冲突。
- 纪录片关键帧、尺度地理、真实材质和物理合理光线。
- 拒绝 AI 海报乱素材、塑料 HDR、过锐微对比。
- 对齐第一步用户关系与情绪策略。
- English subtitle must not exaggerate or add claims beyond the Chinese title.
- Negative 显式写出，不得省略。

## 终态 Markdown

入围组英文 Prompt 全部写完后，在同一条或紧接下一条输出 Markdown 大表 + 完整英文 Prompt。表前或脚注可复述第一步【可扩展话题】摘要，供运营站外裂变；禁止把可扩展话题写进画面可读字。

终态表至少含：

`组号｜Ti｜Vj｜创意变体名｜最终标题｜【高亮片段】｜主体｜画面形式｜角度脚注｜行类型脚注｜构图｜景别｜光线｜情绪｜视觉锤｜八维分与综合分｜英文副标题｜完整英文 Prompt`

完整 Prompt 可用 `<details>` 折叠。仅对已写 Prompt 的组进入终态表；未写 Prompt 的入围组标“未产出”，不进入终态表。

Planet Cover Title 不提供 OpenAI Image API、`baoyu-image-gen`、其它 CLI 出图指引或 `OPENAI_API_KEY` 配置说明。用户自行站外出图时，以终态 Prompt 为准。
