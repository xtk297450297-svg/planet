# 第六步 Prompt 与终态规则

第六步仅对第五步已确认的入围组号执行。第五步未确认前，禁止写任何英文 Prompt。

**视觉风格**：按 **`skill/planet-cover-visual/SKILL.md`** 的风格轨道在每条选 **punch** 或 **documentary_restrained**，**同条禁止混写**互斥光色；全表 **punch 占比宜 65%–75%**。**同时**必须遵守 `skill/planet-cover-visual/SKILL.md`「视觉风格多样性强制规则」分布（地理杂志封面 ~15% / 星球纪录片风 ~35% / 编辑拼贴 ~15% / 手绘纸感 ~5% / 纪实克制 ~20% / 自由选配池 ~10%从 11 种手法选 ≥2 种），**禁止**整批所有条使用同一句 Style 描述。本文约束 Prompt 小节、≤400 词、画面可读字、终态 Markdown 与禁令。

## 写 Prompt 前

为本批入围组写 Prompt 前，先打开并使用：

1. **`skill/planet-cover-typography/SKILL.md`**（`Typography` + `Composition` 标题摆位 + `Quantified look` 量化；**不得**据此编写按条目外分列的 look 归纳表）。
2. **`skill/planet-cover-visual/SKILL.md`**（画幅、两元可读字、图内中文 **≤12 汉字标点不计**、气质与 `lane`、竖版等硬规则；**移动端控件避让**等软建议见该子技能末尾「移动端预览」段）。
3. 当前行为 `脸·主持参考` 时，优先打开 `ip-host-face-turnaround.png`，把人物特征写成可执行英文描述；图片缺失时使用本文的文字人设兜底，并在交付中提示用户补图。

须在写光色时 **对照** `skill/planet-cover-typography/SKILL.md` 的区间与禁令，**禁止**仅凭记忆乱写；英文 Prompt 的结构与措辞以本文为准。禁止把文件名当作主画面指令。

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
| 3 | 单独数字不等于参考 LUT / 模型易塑料电影感 | 每条先定 `lane=punch` 或 `lane=documentary_restrained`（见 `skill/planet-cover-visual/SKILL.md`），**同条禁混光色**；`Style`/`Quantified look` 写 highlight rolloff (shoulder)、shadow toe、midtone separation、print contrast intent、specific complementary bias（teal shadow vs amber key）、grain / paper texture 强度区间 | `plastic HDR halos, over-sharpened micro-contrast` |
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
- `Texture / Material Quality`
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

## Texture / Material Quality

每条 Prompt 必须独立描写画面表面质感，**禁止省略、禁止只写颜色不写材质**。按以下三项写：

- **主表面材质**：画面主体的可信物理材质。不能只写 "blue sea"——要写 "deep water with suspended sediment, light scattering through particulate matter, cold abyssal darkness below the thermocline"。材质词库：rust-pitted steel, salt-crusted concrete, wet sedimentary strata, frost-cracked rock face, oxidized copper patina, polished machinery oil-sheen, rain-soaked asphalt, wind-scoured sandstone, condensation-beaded surface
- **画面介质感**：本行对应的质感家族（参照 `references/cover-type-texture-mapping.md` 18 个家族），写清是实拍摄影 / CG 剖面 / 拼贴纸感 / 微距材质 / 绘画笔触等，以及该介质特有的表面特征。**禁止所有条默认写成 "cinematic photography"**
- **颗粒与表面细节**：grain intensity、paper texture、dust motes、moisture sheen、surface wear、oxidation、patina 的具体程度和分布位置。不能只写 "film grain" 而不写强度和位置
- **禁止的廉价质感**：在 Negative 中显式排除 plastic smoothness, toy-like gloss, airbrushed HDR, default CGI cleanliness, perfectly uniform surfaces with no wear

质感描写必须与 `Style` 节自洽、与 `Quantified look` 的 grain/saturation 不矛盾。纪实克制类 (`lane=documentary_restrained`) 必须写清 1–3 条"可拍证据"（见 `skill/planet-cover-visual/SKILL.md`「生活真实感」），如"索网节点真实锈蚀""岩层理清晰可辨""水面悬浮颗粒物"。

## Typography、高亮、Composition、Quantified look

以上四节的完整规则、参数与输出模板已迁至 **`skill/planet-cover-typography/SKILL.md`**（含 ZONE 空间合同、字体气质、局部高亮、字效工艺、Composition 标题摆位、双轨 Quantified look 写法）。

本节仅保留硬性边界：

- 画面短文案 **≤12 汉字**（标点不计），与第二步主标题字数脱钩
- 画面内**仅中文主块 + 英文副块两块**可读字
- 主标题块视觉面积约 **45%–65%**，具体构图约束见 `skill/planet-cover-visual/SKILL.md`
- **每条 Prompt 的 Typography / Quantified look 须独立写全**，禁止”同前”或共用归纳表
- Prompt 正文不得以 “match xxx.jpg” 为主指令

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

## 交付前质量门（强制，全部通过才输出 Prompt）

每条 Prompt 写完须逐项自检。任一项不满足即回修，**全部满足才交付该条**。

### 正向必须（每条 Prompt 必须达成）

1. **标题第一视觉**：中文主标题为画面第一视觉层；图内主块 ≤12 汉字（标点不计）；两行时同一 primary 层级
2. **标题像设计过的海报字**：有字体气质（书法飞白 / 牌匾 / 海报体 / 石刻 / 渐变材质之一），禁止仅"粗大白字"
3. **单一视觉锤**：除标题外，仅 1 个主题锚点（山河 / 工程 / 文物 / 设备等），占画面主体面积主导
4. **空间咬合**：标题与主体至少一种关系——轻遮挡、沿结构线摆位、共光源 rim、雾层分离、压印/嵌入材质；禁止漂浮字幕条
5. **电影关键帧**：有明确主光方向、纵深、尺度感；允许颗粒与克制体积光，禁止平涂灰底
6. **色彩有停顿点**：至少一组互补或强对比记忆色（如金/蓝、橙/青、红/黑）；标题或主体须比背景更亮或更清晰
7. **知识命题可见**：观众 1 秒内能感到"这是一部讲某地/某工程/某文明知识的纪录片封面"，而非纯好看壁纸
8. **中英克制**：英文副块视觉重量约为中文主块 35%–55%；英文须为中文标题忠实短译，不夸大
9. **机构纪录片气质**：
   - 无廉价霓虹、赛博 HUD、塑料 HDR 光晕
   - 无营销号式惊悚空洞词（shock / unbelievable / world-changing）
   - 主体与地理/工程/文明锚点有可核验落点，非纯好看壁纸
10. **材质可信**：Prompt 包含 `Texture / Material Quality` 节；画面主体有明确物理材质描写（锈蚀/盐壳/湿岩层/冰晶/金属氧化等），禁止只写颜色不写材质；质感描写与 Style 节不矛盾

### 验收自检（缩略图视角逐条核对）

| # | 验收项 | 标准 |
|---|--------|------|
| 1 | 缩略图可读 | 极小尺寸下先看到中文主标题，再看到主体锚点 |
| 2 | 字数 | 图内中文主块 ≤12 字，无第三块可读 slogan |
| 3 | 中心 | 主体 + 标题以外，无 competing 大面积元素 |
| 4 | 对比 | 存在明确最亮或最高对比区，非全图灰泥 |
| 5 | 字体 | 非默认 sans 白块；有材质/飞白/渐变/压印至少一项 |
| 6 | 可信 | 工程/地理像真实纪录片帧，非游戏概念图 |
| 7 | 合规 | 无 logo/UI/错误地图/敏感符号 |
| 8 | 字间节奏 | 核心关键字与其余字有明显大小差异（≥20%），且至少 2 个字与画面元素有不同交互方式 |
