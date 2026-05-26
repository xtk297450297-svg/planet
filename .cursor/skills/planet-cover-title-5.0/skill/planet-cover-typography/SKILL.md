# Planet Cover Typography（画面字块、短文案与光色量化）

为父技能第六步每条入围 Prompt 生成 Typography + Composition 标题摆位 + Quantified look 三个小节。核心规则：画面短文案 ≤12 汉字、SPC 三层策略（所有标题通用）、字块两元、ZONE 空间合同、字体气质与字效、局部高亮、双轨光色量化。每条独立写全，禁止"同前"或共用归纳表。

## 字数核心规则（最高优先级）

| 项目 | 上限 | 说明 |
|------|------|------|
| 画面短文案（中文） | **≤12 汉字** | 标点、空格不计入；仅约束图内可读主块；与第二步主标题字数脱钩 |
| 第二步主标题 `T1`–`T50` | ≤20 字（超标 ≤2 至 29） | 见 `references/title-rules.md`；绝不作为画面短文案的字数目标 |

**严禁混淆**：写 Prompt 时不得把第二步主标题裁短去匹配画面短文案上限。

## 画面短文案选择优先级（最高优先级）

写每条 Prompt 的 `Chinese on-image text` 前，**必须**按以下顺序判断，**禁止跳过优先级 1 直接拆词**。

**优先级 1：完整标题直接上屏（优先于一切拆分策略）**

若第二步最终主标题 **≤12 汉字（标点、空格不计入）**，则**直接使用完整标题作为画面短文案**。禁止再拆成碎片、禁止提取所谓"核心词"。

- 例：标题「琼州海峡，凭什么这么难过？」11 汉字 → 画面短文案「琼州海峡，凭什么这么难过？」
- **禁止**：标题 11 字，却写画面字「20公里」→ 观众看不懂、语义丢失
- 即使标题中某词"更有视觉冲击力"，也**禁止**用孤词替换完整标题

**优先级 2：标题 >12 汉字时，启用下方 SPC 三层策略**

仅当第二步最终主标题 **>12 汉字** 时才启用下方「画面短文案提炼（SPC 三层策略）」。

**语义自足性硬约束（横跨优先级 1 和 2）**

画面短文案必须是**观众一眼能独立理解的自足语义单元**。以下均为不合格：

- 纯数字无上下文（如「20公里」「51.58」「1.45兆帕」）→ 观众不知道指什么
- 单个无上下文词脱离标题无法理解的碎片（如「很难」「凭什么」「这一条」）
- 禁止为了"短"而牺牲语义完整度

合格示例：
- 完整问句：「凭什么这么难过？」「还要等多久？」
- 完整陈述：「海底太狠」「12条断裂带」「盾构钻到海槽下面」
- 完整名词短语带动词/形容词锚点：「还在坐轮渡」「90%靠轮渡」

## 画面短文案提炼（SPC 三层策略）

**所有标题通用。**≤12 汉字也拆 S/P/C 三层，三层可在同一行内混合、也可分行独立、也可某层竖排。仅当标题 >12 汉字时额外启用「优先级 2」字面筛选（见上方）。

**S 层（主体层）：身份锚点**
- 标题的"主语"——这是什么/在讲什么。观众 1 秒内建立认知锚点
- 视觉：沉稳清晰；cap-height 为画面短边 18%–28%
- 颜色：中性或冷调主色（白/银/青灰/冰蓝），不与 P 层争抢
- 材质：可信哑光或半光泽（石刻/冰晶/纸纹/氧化金属），不超 P 层亮度
- 字体：从 `references/font-style-library.md` 独立选，偏稳重（display serif / clerical / condensed sans / 石刻铭文）
- 方向：默认横排；≤3 字时可竖排（右起下行）

**P 层（爆点层）：记忆钩子**
- 标题的"谓语核心"——最有冲击力的 1–2 个汉字（隐喻词、反差词、动词锚点）
- 视觉：最大、最亮、最突出；cap-height 为 S 层的 1.5–2.0×
- 颜色：与 S/C 层形成 ≥40% 明度差或 ≥60° 色相角（如 S 冷白→P 暖金；S 青灰→P 橙红）
- 材质：与 S/C 层不同类（S 石刻→P 镜面金属；S 纸纹→P 光泽釉面；S 冰晶→P 熔金）
- 字体：从 `references/font-style-library.md` 独立选，偏冲击力（brush calligraphy / running script / 特粗 display / 手写爆发感）
- 方向：默认横排；可竖排（单字竖排天然成立；两字可上大下小竖排）
- **P 层可横向侵入 S 层行空间**——与 S 层共享同一行顶部对齐，S 层须相应缩短腾出宽度，合并横向跨度 ≤75% 画宽，左右各 ≥10% 边距
- **P 层可纵向跨行**——cap-height 可跨 2 行高度，但顶部不超 S 层顶部、底部不超英文副标题底部
- **P 层字不得重复出现在 S/C 层或画面其他位置**

**C 层（语境层）：语义补全**
- 补全 S+P 之外剩余字符，确保语义完整
- 视觉：最小最轻；cap-height 为 S 层的 0.6–0.8×——可读但不抢
- 颜色：与 S 层同色系但更淡/更透（降低不透明度或饱和度，非纯透明消失）
- 材质：与 S 层同材质家族但更简化（S 深石刻→C 浅石刻；S 亮冰晶→C 雾面冰）
- 字体：与 S 层同字体家族但更轻字重
- 方向：跟随 S 层方向；S 层竖排时 C 层也竖排；C 层与 P 层须保持语义上的相邻关系，可紧贴 P 层形成 GROUP

**三层字符互不重复**：S/P/C 三层使用的汉字不得重叠。P 层选字不得同时出现在 S 层或 C 层。

提炼原则：S 层 = 标题去掉 P 层词后的主语部分；P 层 = 最有冲击力的 1–2 个汉字；C 层 = 剩余修饰语。完整标题原意通过 S+P+C 三层共同承载 + 英文副标题补全，不另增可读字。

## 中英层级

- 英文块整体视觉重量约为中文主块的 **35%–55%**
- 英文副在 cap-height / area / opacity 上约为中文主块的 **40%–55%**，或短边 **10%–18%**
- S 层（主体层）cap-height 宜约占画面短边 **18%–28%**；P 层（爆点层）cap-height 为 S 层的 1.5–2.0×，整体中文系统视觉主导约 **45%–65%**（见 `../planet-cover-visual/SKILL.md` 构图硬约束）
- **禁止**中英两大块同字号、同字重、同强调色；**禁止** S/P/C 三层同色、同材质、同字体

## 中文主块断行规则

- 按语义断句排成 1–3 行，汉字合计仍须 ≤12
- **强制断行条件**：若单行标题按目标 cap-height（短边 24%–40%）计算，字块总宽度超过画面宽度的 **75%**，则必须断行——禁止单行顶满左右边缘
- **横向合并宽度上限**：同一行内多层字符的合并水平跨度（最左字符左缘→最右字符右缘）≤ 画面宽度的 75%，且左右各保留 ≥10% 边距。P 层横向侵入 S 层行空间时，S 层须相应缩短（减少字数或缩小字距），为 P 层腾出宽度
- **最小侧边距**：标题块左右边缘距画面边界各保留 ≥10% 画面宽度，字符不得贴边
- 多行视为同一 primary 层级：行间字高差异宜 20%–32%，避免一行像副标
- 不再写入"中央 4:3 / 绿框几何安全区"指令

## ZONE 空间合同（可选）

在 `Typography (on-image text)` 中可追加 ZONE 写法，帮助模型理解字层与画面的空间职责。须服从字块两元规则（见 `../planet-cover-visual/SKILL.md`），ZONE 是对两块落位与层级的合同化描述，不得借机增加第三块可读字。

```text
TYPOGRAPHY — MULTIPLE TEXT ZONES:
ZONE 3 — [upper-mid / lower-mid / left band / …]: primary Chinese on-image text "<≤12 Han chars>", cap-height ~24–40% of short edge, dominant editorial weight, placement strategy vs subject.
ZONE 1 — [upper-right / upper-left / …]: secondary English subtitle "<line>", condensed sans, muted color, total secondary visual weight ≈ 35–55% of Chinese primary.
```

**ZONE 2**（纵列/侧缘辅助）：默认不写；若启用则承载英文副块的第二行或极短侧缘标注，总视觉权重仍落在 ZONE 1 的 35%–55% 副区规则内。**ZONE 4**（底部 metadata）：默认不生图；若用户书面要求电影字报式角标，仅允许一行极低对比的极短拉丁装饰文字，不得中文。优先建议由后期 PS/Figma 叠加。

若使用 ZONE，须在 Typography 内仍写出 Chinese on-image text 与 English subtitle 的具体字符串。

## 字体气质

可选：brush calligraphy / running script / clerical-inspired / display serif / condensed sans / hand-lettered。

书法系须写明 ink density、dry-brush amount、stroke contrast 区间。装饰允许：字距节奏、轻斜切、极克制描边 ≤4–8px @1080p。

**禁止**：廉价营销花体、模板粗黑无衬线块作为唯一呈现、彩虹厚描边、贴纸爆炸字、可读性崩坏。**不强制**中文必须使用无衬线。

具体样式描述参考 `references/font-style-library.md`，按标题情绪和画面风格匹配最接近的字体方向展开描写。每条 Prompt 的 `Chinese title style` 必须写出完整的五维字体描述（字形结构 / 字效材质 / 颜色关系 / 光影空间 / 视觉气质），见输出模板。

## 局部高亮（可选）

创意行【高亮片段】或本步书面指定时启用；未指定写 `**no inline highlight**`。

- 来源：画面短文案的连续子串
- 范围：单字 1 个，或同一 primary 行内连续 2–4 字
- 手法：色相偏移（约 ±60°–120°）、适度提高饱和/字重半级、低–中材质底纹
- 尺度：单字约 1.25×–1.8× 邻字高；词组约 1.08×–1.22× 同邻行余字整体
- 英文副块至多 1 词同级凸显
- 禁止：彩虹厚描边、贴纸爆炸字、借高亮新增第三语义行

## 字效与平面工艺补强

主标须按五维框架写全（见输出模板 `Chinese title style`）：

- **字形结构**：笔画粗细、字距疏密、边角锐圆、重心高低、方正/拉伸/倾斜/圆润
- **字效材质**：材质（metallic brush edge / mineral dust / paper fiber / slight emboss）+ 边缘（micro chipped ink / dry-brush tail / glow rim）+ 与背景关系（multiply on mist / screen on dark band / slight occlusion by subject）+ 表面纹理细节
- **颜色关系**：主色/辅色/渐变方向/冷暖倾向/饱和度区间
- **光影空间**：平面/浮雕/立体/厚切/压印 + 高光/阴影/投影/反光
- **视觉气质**：3–5 个准确设计气质词

具体样式参考 `references/font-style-library.md`，字效材质参考 `references/font-effect-library.md`。

**Negative 必加**：`flat vector text, uniform fill, default sans sticker`

## Composition 标题摆位

- **S+P+C 合并标题块以画面几何中心为唯一锚点**：水平居中 + 垂直居中。块心 = 画面几何中心，偏移量 **0**。禁止以主体内容（天际线/海面/结构物/分界线等）为参照偏移整个标题块——主体与标题的空间关系通过**四层纵深模型的重叠**实现（标题压住主体 30%–70%），而非通过移动标题块去"找"主体
- 同一行内字符的 baseline 可做轻微弧排以跟随背景结构线起伏，但这是**行内字符级微调**，不是块级位移
- 块级微倾通常 ≤6°
- **标题主体咬合（强制）**：标题与主体至少一种空间关系（遮挡、穿插、投影、发光边、前景雾/人物局部遮挡、沿结构线取势）。咬合通过**标题块与主体在 Z 轴重叠**实现——标题固定在画面中心，主体在标题后方，二者自然产生前后遮挡关系。无咬合则判为"贴字感过强"，须重写
- 禁止在 Prompt 中写死几何安全区——不出现 "green box" "safe zone" "4:3 safe area" "4:3 core" 等字样
- 禁止以主体位置（"sea surface" "tunnel zone" "storm sky" 等）描述标题块的整体垂直位置；标题块锚定点始终是画面几何中心

### 字符级排版节奏（强制）

标题内至少满足以下 3 项中的 2 项：

**1. SPC 三层视觉落差（强制，对齐 SPC 三层策略）**
- **S 层（主体层）**：中性主色、沉稳材质、稳重字体，画面认知锚点；cap-height 约占短边 18%–28%
- **P 层（爆点层）**：cap-height 为 S 层 1.5–2.0×；颜色与 S 层形成 ≥40% 明度差或 ≥60° 色相角；材质与 S 层不同类；字体可独立于 S/C 层；可竖排
- **C 层（语境层）**：cap-height 为 S 层 0.6–0.8×；与 S 层同色系但更淡/更透；与 S 层同材质家族但更简化；字体与 S 层同家族更轻字重
- **禁止**：三层等大、同色、同材质、同字体；P 层字重复出现在 S/C 层

**2. 逐字画面交互差异**
- 至少 2 个不同字符与画面主体发生 **不同方式** 的空间关系
- 示例：关键字压在山脊线上 / 虚词被雾层半透 / 末字被前景局部遮挡 / 首字投阴影于主体表面
- **禁止**：整排统一处理（如"标题下半被遮挡"式的一刀切）

**3. 字符错位/偏移**
- 同一行内至少 2 个字符偏离统一基线，方向与幅度因字而异
- 上浮 +5%–12% cap-height，或下沉 −5%–10%
- 错位须有视觉理由（如跟随背景结构线起伏、强调关键字的跳跃感、模拟手写节奏）
- **禁止**：所有字等高等基线、纯机械排版

**尺寸变化方向**（从以下 3 种节奏模式中至少选 1 种）：
- **递减**：首字最大 → 末字最小，形成透视纵深
- **跳跃**：中间某关键字突出放大，其余字相对均等
- **反向**：首尾大、中间小，形成包裹感

## Quantified look 必备项（每条独立写全）

```
- aspect ratio: 16:9
- key light: <方位 + 高度，如 raked low-angle from upper-left, ~25° elevation>
- fill ratio: <如 4:1 / 8:1>
- color temperature: <如 4200K cool key + 5800K warm rim>
- fog / haze: <强度区间，如 low atmospheric haze / medium volumetric mist>
- depth of field: <浅/深/大景深 + 主体焦平面>
- saturation cap: <按 lane 写>
- contrast intent: <按 lane 写；纪实轨须写 subject-title luminance gap ≥ 30%>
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
- SPC layer breakdown:
  - S 层: "<字符>" | 字体: <style> | 方向: <横排/竖排> | cap-height: ~<18–28>% short edge | 材质: <description> | 颜色: <hex>
  - P 层: "<字符>" | 字体: <style> | 方向: <横排/竖排> | cap-height: ~<1.5–2.0>× S 层 | 材质: <description, different from S> | 颜色: <hex, ≥40% luminance or ≥60° hue vs S> | 空间侵入: <横向与 S 同排右侧 / 纵向跨 2 行 / 等>
  - C 层: "<字符>" | 字体: <style, S 同家族 lighter> | 方向: <横排/竖排> | cap-height: ~<0.6–0.8>× S 层 | 材质: <description, S 同家族简化> | 颜色: <hex, S 同色系更淡>
  - P+C GROUP: <C 层与 P 层的空间关系——紧贴左侧、上方引导、可控间隙等>
- Chinese title style (unified across S/P/C, noting per-layer differences):
  - 字形结构: S 层 <…> / P 层 <…> / C 层 <…>
  - 字效材质: S 层 <…> / P 层 <…> / C 层 <…>
  - 颜色关系: S 层 <…> / P 层 <…> / C 层 <…>
  - 光影空间: S 层 <…> / P 层 <…> / C 层 <…>
  - 视觉气质: <3–5 个准确设计气质词>
  - 三层颜色区分: S <color> ≠ C <color> ≠ P <color>
- English subtitle (secondary): "<英文短译>" — must not exaggerate beyond the Chinese title
- Hierarchy: English block ≈ 40–55% visual weight of Chinese primary; English locked beneath Chinese group, same horizontal bounds
- Inline highlight: <exact character span + handling + scale ratio> 或 **no inline highlight**

Composition (excerpt for title placement):
- Title block horizontally centered, vertical placement driven by subject composition; baseline centering is default
- Placement refinement vs subject: <e.g., baseline along the engineering structure, slight 4° tilt aligned with diagonal motion line>
- Line break strategy: up to 3 lines; semantic break at "<断点>", inter-line height delta ≤25%
- **Combined width budget**: S+P combined horizontal span in same row ≤ 75% frame width; left/right margins ≥ 10% each. If P 层 intrudes into S 层's row, S 层 must shorten accordingly.
- SPC spatial relationship: S 层 <row/position> | P 层 <intrusion direction: horizontal into S row / vertical spanning 2-line height / both> | C 层 <position relative to P>
- Semantic size contrast: P 层 ~1.5–2.0× S 层 cap-height; C 层 ~0.6–0.8× S 层; rhythm pattern: <递减/跳跃/反向>
- Per-character subject interaction: <字A> <关系> <画面元素>; <字B> <关系> <画面元素> — at least 2 characters with different interaction types
- Baseline stagger: <哪几个字> offset by <幅度与方向>, driven by <视觉理由>
- No "green box" / "safe zone" / "4:3 safe area" / "4:3 core" wording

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
