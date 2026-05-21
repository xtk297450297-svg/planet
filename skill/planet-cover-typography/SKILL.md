# Planet Cover Typography（画面字块、短文案与光色量化）

为父技能第六步每条入围 Prompt 生成 Typography + Composition 标题摆位 + Quantified look 三个小节。核心规则：画面短文案 ≤12 汉字、字块两元、ZONE 空间合同、字体气质与字效、局部高亮、双轨光色量化。每条独立写全，禁止"同前"或共用归纳表。

## 字数核心规则（最高优先级）

| 项目 | 上限 | 说明 |
|------|------|------|
| 画面短文案（中文） | **≤12 汉字** | 标点、空格不计入；仅约束图内可读主块；与第二步主标题字数脱钩 |
| 第二步主标题 `T1`–`T50` | ≤20 字（超标 ≤2 至 29） | 见 `references/title-rules.md`；绝不作为画面短文案的字数目标 |

**严禁混淆**：写 Prompt 时不得把第二步主标题裁短去匹配画面短文案上限。最终标题不必完整出现在画面内。

## 画面短文案提炼

来源（择一或合并）：最终标题的核心钩词 / 创意变体名 / 视觉锤 / 角度脚注 / 金句式表达。

提炼原则：优先保留最有画面钩子和传播记忆点的词组；须对齐最终标题的核心认知，禁止生成语义无关的图内字。

## 中英层级

- 英文块整体视觉重量约为中文主块的 **35%–55%**
- 英文副在 cap-height / area / opacity 上约为中文主块的 **40%–55%**，或短边 **10%–18%**
- 中文主块 cap-height 宜约占画面短边 **24%–40%**（单行字高参考）
- 主标题块整体视觉面积/主导权约 **45%–65%**（见 `../planet-cover-visual/SKILL.md` 构图硬约束）
- **禁止**中英两大块同字号、同字重、同强调色

## 中文主块断行规则

- 允许按语义断句排成最多 2 行，两行汉字合计仍须 ≤12
- 两行视为同一 primary 层级：行间字高差异宜 ≤20%–32%，避免一行像副标
- 不再写入"中央 4:3 / 绿框几何安全区"指令

## ZONE 空间合同（可选）

在 `Typography (on-image text)` 中可追加 ZONE 写法，帮助模型理解字层与画面的空间职责。须服从字块两元规则（见 `../planet-cover-visual/SKILL.md`），ZONE 是对两块落位与层级的合同化描述，不得借机增加第三块可读字。

```text
TYPOGRAPHY — MULTIPLE TEXT ZONES:
ZONE 3 — [upper-mid / lower-mid / left band / …]: primary Chinese on-image text "<≤12 Han chars>", cap-height ~24–40% of short edge, dominant editorial weight, placement strategy vs subject.
ZONE 1 — [upper-right / upper-left / …]: secondary English subtitle "<line>", condensed sans, muted color, total secondary visual weight ≈ 35–55% of Chinese primary.
```

**ZONE 2**：默认不写。**ZONE 4**（底部 metadata）：默认不生图；若用户书面要求电影字报式角标，仅允许一行极低对比的极短拉丁装饰文字，不得中文。优先建议由后期 PS/Figma 叠加。

若使用 ZONE，须在 Typography 内仍写出 Chinese on-image text 与 English subtitle 的具体字符串。

## 字体气质

可选：brush calligraphy / running script / clerical-inspired / display serif / condensed sans / hand-lettered。

书法系须写明 ink density、dry-brush amount、stroke contrast 区间。装饰允许：字距节奏、轻斜切、极克制描边 ≤4–8px @1080p。

**禁止**：廉价营销花体、模板粗黑无衬线块作为唯一呈现、彩虹厚描边、贴纸爆炸字、可读性崩坏。**不强制**中文必须使用无衬线。

## 局部高亮（可选）

创意行【高亮片段】或本步书面指定时启用；未指定写 `**no inline highlight**`。

- 来源：画面短文案的连续子串
- 范围：单字 1 个，或同一 primary 行内连续 2–4 字
- 手法：色相偏移（约 ±60°–120°）、适度提高饱和/字重半级、低–中材质底纹
- 尺度：单字约 1.25×–1.8× 邻字高；词组约 1.08×–1.22× 同邻行余字整体
- 英文副块至多 1 词同级凸显
- 禁止：彩虹厚描边、贴纸爆炸字、借高亮新增第三语义行

## 字效与平面工艺补强

主标须写**材质 + 边缘 + 与背景关系**：
- **材质**：metallic brush edge / mineral dust / paper fiber / slight emboss
- **边缘**：micro chipped ink / dry-brush tail / glow rim
- **与背景关系**：multiply on mist / screen on dark band / slight occlusion by subject

**Negative 必加**：`flat vector text, uniform fill, default sans sticker`

## Composition 标题摆位

- 禁止默认呆板水平居中条贴字
- 用英文描述 title placement strategy：沿天际线/地形折线/工程结构边缘取 baseline、轻微弧排、与主体对角或速度线对位、借暗部带/雾面或亮部边缘嵌入场景
- 块级微倾通常 ≤6°
- **标题主体咬合（强制）**：至少一种空间关系（遮挡、穿插、投影、发光边、前景雾/人物局部遮挡、沿结构线取势）。无则判为"贴字感过强"，须重写
- 禁止在 Prompt 中写死绿框/中央 4:3 几何安全区
- 写明 title block 与 subject 的相对位置、借景与层级

## Quantified look 必备项（每条独立写全）

```
- aspect ratio: 16:9
- key light: <方位 + 高度，如 raked low-angle from upper-left, ~25° elevation>
- fill ratio: <如 4:1 / 8:1>
- color temperature: <如 4200K cool key + 5800K warm rim>
- fog / haze: <强度区间，如 low atmospheric haze / medium volumetric mist>
- depth of field: <浅/深/大景深 + 主体焦平面>
- saturation cap: <按 lane 写>
- contrast intent: <按 lane 写>
```

可按需追加：grain、paper texture、scanline、bloom、chromatic aberration（须克制）。

## 双轨写法

### `lane=punch`
- **saturation cap**：`high saturation, controlled to avoid plastic HDR halo and color spill onto main typography; not desaturated`
- **contrast intent**：`strong print contrast, deep shadow toe + bright highlight rolloff; complementary color block separation`
- 配套：高饱和互补（teal/amber、blue/orange、black/gold）；深底 + 暖亮主字
- 禁止：plastic HDR halo、过锐微对比

### `lane=documentary_restrained`
- **saturation cap**：`restrained chroma but credible material color; main typography stays separated from background`
- **contrast intent**：`clear light ratio with believable mid-tones; not a full gray wash`
- 配套：材质可信、光比清楚；拒绝廉价霓虹、赛博 HUD
- 禁止：全图灰泥、主字吞进背景

**同条禁止混写**两套互斥光色指令。

## 第六步执行硬规则

1. 禁止编写"多条共用 look 批量归纳表"；每条入围 Prompt 各自写满必备项
2. 可内心对照本文，不得把本文整段当模板粘进每条 Prompt 造成无信息重复
3. 选题真实性、机构调性（`../planet-cover-tone-guard/SKILL.md`）、字块禁令（`../planet-cover-visual/SKILL.md`）始终优先于"流量技巧"
4. 禁止把文件名当作主画面指令（如 "match xxx.jpg"）

## 输出模板

```
Typography (on-image text):
- Chinese on-image text (primary, ≤12 Han chars, punctuation excluded from count): "<画面短文案>"
- Chinese title style: <字体气质 + 笔压/飞白区间>
- Material: <metallic brush edge / mineral dust / paper fiber / slight emboss>
- Edge: <micro chipped ink / dry-brush tail / glow rim>
- Subject relation: <multiply on mist / screen on dark band / slight occlusion by subject>
- English subtitle (secondary): "<英文短译>" — must not exaggerate beyond the Chinese title
- Hierarchy: English block ≈ 40–55% visual weight of Chinese primary
- Inline highlight: <exact character span + handling + scale ratio> 或 **no inline highlight**

Composition (excerpt for title placement):
- Title block placement vs subject: <e.g., baseline along the engineering structure, slight 4° tilt aligned with diagonal motion line>
- Two-line break (if any): semantic break at "<断点>", inter-line height delta ≤25%
- No green-box safe area; no centered horizontal banner default

Quantified look (no filename dependency):
- aspect ratio: 16:9
- key light: <方位 + 高度>
- fill ratio: <比值>
- color temperature: <K 值>
- fog / haze: <强度>
- depth of field: <浅/深 + 焦平面>
- saturation cap: <按 lane>
- contrast intent: <按 lane>
```

## 输出示例

### lane=punch

```
Quantified look (no filename dependency):
- aspect ratio: 16:9
- key light: raked low-angle from upper-right, ~20° elevation, hard-edged
- fill ratio: 6:1, deep shadow side preserved for typography contrast
- color temperature: 4000K key + 6200K cyan rim light
- fog / haze: medium atmospheric haze in mid-ground only, foreground crisp
- depth of field: deep focus on engineering subject, atmospheric falloff in far ground
- saturation cap: high saturation with complementary teal-amber bias, controlled to avoid plastic HDR halo or color spill onto main typography
- contrast intent: strong print contrast; deep shadow toe + bright highlight rolloff; complementary color-block separation between subject and title
- grain: low-medium fine film grain
```

### lane=documentary_restrained

```
Quantified look (no filename dependency):
- aspect ratio: 16:9
- key light: high-noon top-down, ~70° elevation, slightly diffused
- fill ratio: 3:1, mid-tones preserved
- color temperature: 5500K neutral key, faint warm 5800K rim
- fog / haze: low haze, no volumetric beams
- depth of field: shallow on macro subject, soft fall-off background
- saturation cap: restrained chroma in believable material range; main typography stays clearly separated from background
- contrast intent: clear light ratio with believable mid-tones; not a full gray wash; subject-title luminance gap ≥ 30%
- texture: low-medium paper grain
```
