# Planet Cover Typography（画面字块与短文案）

生成英文 Prompt 中 Typography 和 Composition 标题摆位段。核心规则：画面短文案 ≤12 汉字（标点不计入）、字块两元（中文主+英文副）、ZONE 空间合同、字体气质与字效、局部高亮、标题主体咬合。

## 与父技能步骤的对应（防误触）

- **父技能第一步**（文案重点、热点与舆论场快照）**不调用**本 skill。
- 本 Typography **仅**在父技能**第六步**加载。

## 字数核心规则（最高优先级）

| 项目 | 上限 | 说明 |
|------|------|------|
| 画面短文案（中文，画面内可读） | **≤12 汉字** | 标点、空格**不计入**；本上限**只**约束图内可读主块；与第二步主标题字数**脱钩** |
| 第二步主标题 `T1`–`T50` | ≤20 字（超标 ≤2 至 29，含标点；详见父技能 `references/title-rules.md`） | **绝不**作为画面短文案的字数目标 |

**严禁混淆**：写 Prompt 时不得把第二步主标题裁短去匹配画面短文案上限；也不得把「12 汉字」上限反推到主标题。最终标题不必完整出现在画面内。

## 画面字块两元规则

画面内**仅允许两块**可读字：

1. **中文画面短文案**（primary，≤12 汉字，标点不计）
2. **英文副标题/短译**（secondary）

**禁止**：
- Slogan 第三块、角标小字、水印 URL、画面内数据表
- 假顶栏、信息流顶栏装饰、赞助 ticker、底部 logo 排
- 机构 LOGO、合作方、栏目条（默认后期贴片，不写进生图）

## TYPOGRAPHY — ZONE 空间合同

在英文 Prompt 的 `Typography (on-image text)` 中，可追加 **ZONE** 写法，帮助模型理解**字层与画面的空间职责**。**须服从**上文「画面字块两元规则」与 `../planet-cover-platform-rules/SKILL.md` §3：**画面内只允许中文主 + 英文副两块可读语义**；ZONE 是对这两块**落位与层级**的合同化描述，**不得**借机增加第三块中文口号、假顶栏或可读数据表。

推荐英文骨架（粘贴后填入具体内容）：

```text
TYPOGRAPHY — MULTIPLE TEXT ZONES:
ZONE 3 — [upper-mid / lower-mid / left band / …]: primary Chinese on-image text "<≤12 Han characters, punctuation not counted>", cap-height ~24–40% of short edge, dominant editorial weight, placement strategy vs subject (occlusion / crop / align to ridge or structure).
ZONE 1 — [upper-right / upper-left / …]: secondary English subtitle "<line>", condensed sans, muted or complementary color, total secondary visual weight ≈ 35–55% of Chinese primary.
```

**ZONE 2（纵列/侧缘辅助）**：**默认不写**。仅当用户书面需要且内容仍属**同一英文副语义簇**（如两行极短卷标），可并入 ZONE 1 段内描述为 *second line of same secondary block*，总行数 ≤2，且综合视觉重量仍须落在 **35%–55%** 副区规则内。

**ZONE 4（底部 metadata）**：**默认不生图**（避免第三块可读装饰字）。若用户**书面**要求电影字报式角标：仅允许**一行**极低对比的极短拉丁装饰文字，**不得中文**、不得 slogan 语义；并须在 `Constraints` 写明 *thumbnail-illegible, decorative only*。**仍优先建议**由后期 PS/Figma 叠加，不写进生图 Prompt。

与下文「输出模板」二选一或合并：若使用 ZONE，须在 `Typography` 内仍明确写出 **Chinese on-image text** 与 **English subtitle** 的具体字符串，避免 ZONE 空壳。

## 画面短文案的提炼

来源（择一或合并）：
- 最终标题的核心钩词
- 创意变体名
- 视觉锤
- 角度脚注
- 金句式表达

提炼原则：
- 优先保留**最有画面钩子和传播记忆点**的词组
- **≤12 汉字**（与 `../planet-cover-platform-rules/SKILL.md` §3 一致；标点、空格**不计入**字数）
- 须**对齐**最终标题的核心认知；**禁止**生成一个与最终标题语义无关的图内字

## 中英层级（与 `../planet-cover-platform-rules/SKILL.md` §3 取严）

- 英文块整体视觉重量约为中文主块的 **35%–55%**（字高、字重、不透明度或面积综合显著更弱）
- 英文副在 cap-height / area / opacity 上约为中文主块的 **40%–55%**，或短边 **10%–18%**
- 中文主块 cap-height 宜约占画面短边 **24%–40%**（单行字高参考）
- `skill/planet-cover-prompt-reverse/SKILL.md`（构图硬约束）中「主标题块压屏约 **45%–65%**」指**标题块整体视觉面积/主导权**
- **禁止**中英两大块整体同字号、同字重、同强调色

## 中文主块断行规则

- 允许按**语义断句**排成最多 2 行
- 两行仅计汉字合计仍须 **≤12**（与 `../planet-cover-platform-rules/SKILL.md` §3 一致）；**不得**按第二步主标题字数上限（5.0 默认 ≤20，详见父技能 `references/title-rules.md`）放宽图内字数
- 两行视为**同一 primary 层级**：行间字高差异宜 **≤20%–32%**，避免一行像副标
- **不再**写入"中央 4:3 / 绿框几何安全区"指令（避免模型把字缩小成"框内小字幕"）

## 字体气质

可选：
- brush calligraphy（毛笔）
- running script（行楷）
- clerical-inspired（隶书碑味）
- display serif（装饰宋体 / 碑刻感）
- condensed sans / heavy sans
- hand-lettered（手写）

**书法系**须写明：ink density、dry-brush amount、stroke contrast 的区间（如 *low–medium dry-brush edge*、*high stroke contrast*）。

**禁止**：
- 廉价营销花体、厚糊边、整行无笔变化的"模板粗黑无衬线块"作为唯一呈现
- 彩虹厚描边、贴纸爆炸字、电商促销爆炸字
- 满屏彩虹渐变描边、低俗江湖体、可读性崩坏

**装饰允许**：字距节奏、轻斜切、极克制描边 ≤4–8px @1080p（随主标字高同比放大）。

**不强制**：中文或英文必须使用无衬线。"中文须中强简洁无衬线"、"缩略图优先无衬线"等只是可选示例，**禁止**写成本技能或机构的强制规范。

## 局部高亮（可选）

创意行【高亮片段】或本步书面指定时启用；未指定则在 Typography 末尾写 `**no inline highlight**`。

- **来源**：必须是画面短文案的连续子串
- **范围**：单字 1 个，或同一 primary 行内连续 2–4 字
- **手法**：色相偏移（约 ±60°–120°）、适度提高饱和 / 字重半级、低–中材质底纹或内阴影
- **尺度**：单字约 **1.25×–1.8×** 邻字高；2–4 字词组约 **1.08×–1.22×** 同邻行余字整体
- **写法**：在 Typography 写明 *exact character span*、handling、scale vs neighbors、与主光 / 背景的对比关系
- **英文副块**：紧贴一词的同级凸显**至多 1 词**，仍 secondary
- **禁止**：彩虹厚描边、贴纸爆炸字、借高亮新增第三语义行或额外口号

## 字效与平面工艺补强（对抗"AI 默认平字"）

主标须写**材质 + 边缘 + 与背景关系**：

- **材质**：metallic brush edge / mineral dust / paper fiber / slight emboss
- **边缘**：micro chipped ink / dry-brush tail / glow边
- **与背景关系**：multiply on mist / screen on dark band / slight occlusion by subject hair
- **局部标点图形**：stylized question mark shape, same texture family

**Negative 必加**：
```
flat vector text, uniform fill, default sans sticker
```

**兜底**：交付脚注可建议字与顶栏在 PS/Figma 精修；Prompt 仍须写到可生成层。

## Composition 标题摆位

写在 `Composition` 小节内、与 Typography 交叉描述：

- **禁止**默认呆板水平居中条贴字
- 用英文描述 *title placement strategy*：
  - 沿天际线 / 地形折线 / 工程结构边缘取 **baseline**
  - 轻微弧排、与主体对角或速度线对位
  - 借暗部带、雾面或亮部边缘嵌入场景
- **块级微倾**通常 ≤6°；单字微倾与字体气质上限取严
- **标题主体咬合（强制）**：标题不能只是贴在背景上的平面字幕；须与主视觉锤产生至少一种空间关系：遮挡、穿插、投影、发光边、前景雾 / 线缆 / 人物局部遮挡、沿工程结构线或地形线取势。**若无上述关系**，判为"贴字感过强"，**重写** Composition / Typography
- **禁止**：在 Prompt 中写死绿框 / 中央 4:3 几何安全区
- 写明 title block 与 subject 的相对位置、借景与层级

## 输出模板

```
Typography (on-image text):
- Chinese on-image text (primary, ≤12 Han chars, punctuation excluded from count): "<画面短文案>"
- Chinese title style: <字体气质 + 笔压/飞白区间，如 brush calligraphy with low–medium dry-brush edge, high stroke contrast>
- Material: <metallic brush edge / mineral dust / paper fiber / slight emboss>
- Edge: <micro chipped ink / dry-brush tail / glow rim>
- Subject relation: <multiply on mist / screen on dark band / slight occlusion by subject silhouette>
- English subtitle (secondary, line 1[/line 2]): "<英文短译>" — must not exaggerate beyond the Chinese title
- Hierarchy: English block ≈ 40–55% visual weight of Chinese primary
- Inline highlight: <exact character span + handling + scale ratio> 或 **no inline highlight**

Composition (excerpt for title placement):
- Title block placement vs subject: <e.g., baseline along the engineering structure, slight 4° tilt aligned with diagonal motion line, partially occluded by foreground crane silhouette>
- Two-line break (if any): semantic break at "<断点>", inter-line height delta ≤25%
- No green-box safe area; no centered horizontal banner default
```