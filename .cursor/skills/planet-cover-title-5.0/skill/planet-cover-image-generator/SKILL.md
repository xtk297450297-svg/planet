---
name: planet-cover-image-generator
description: >-
  星球研究所式封面文案包与英文生图 Prompt。输入 N 条标题 → 产出 N×5 行创意方案 → 八维打分 → 英文 Prompt（纯文本块，不出图）。独立模式直接提交自有标题；也可由 planet-cover-title-5.0 父技能全流程调用。触发词：生成封面、批量生成封面、标题prompt。
---

# Planet Cover Image Generator（封面生成技能）

> 输入标题 → 输出封面创意方案 + 英文生图 Prompt。纯文本交付，不出图、不提供本机出图脚本。

## 定位

服务地理 / 科学 / 人文纪录片向短视频封面。机构级科普调性优先，禁止营销号感。只交付纯文本英文 Prompt；不调用出图 API/CLI。

## 触发词

| 类型 | 示例说法 |
|------|----------|
| 封面向 | `生成封面`、`批量生成封面`、`封面文案包`、`封面方案` |
| Prompt 向 | `标题prompt`、`英文 Prompt 包`、`封面 prompt` |
| 流程口语 | `帮我生成封面`、`给这些标题写 Prompt`、`做一批封面方案` |

**不误触**：用户明确要 **50 标题** / **文案分析** 等入口时，应由 `planet-cover-title-5.0` 父技能承接；用户只要 **单张封面一条 Prompt** 且不跑创意表全流程时，改用仓库内 `cover-openai-image2-master` 或 `baoyu-image-gen`。

## 两种运行模式

### 模式 A：独立运行（用户直接调用）

用户直接提交 N 条自有标题（N ≤ 10），附可选主题方向/情绪基调。

- 每标题生成 **5 个创意变体** → **N×5 行创意表**
- 无需第一步文案分析
- 无〔专业向/放飞向〕分流要求
- 全表 punch 占比宜 65%–75%

**输入格式示例**：

```
生成封面：
1. 中国天眼，今年十岁了
2. 为了治水，建了个平行时空
3. 这条河养活了半个中国

主题方向：地理工程
情绪基调：震撼 + 敬畏
```

### 模式 B：被父技能调用

父技能（planet-cover-title-5.0）传入：

- 50 条标题（T1–T50）+ 0–5 条用户自带标题（U1–UN）
- 方向权重（脸·主持参考 5 行 / 机构·* 45 行）
- 第一步全部字段
- 每标题 **1 个变体 V1** → **50–55 行创意表**

本模式不询问主题方向（已在父技能完成）。

## Sub-skill 引用表

本技能加载以下嵌套子技能（按相对路径 Read）：

| Sub-skill 路径 | 调用时机 |
|----------------|---------|
| `../planet-cover-visual/SKILL.md` | 模式 A/B：选画面母题与风格轨道、主体九类映射、生活真实感、强设计概念、字块规则；模式 B 额外读反向分析 |
| `../planet-cover-table-dedup/SKILL.md` | 创意表交付前去重校验 |
| `../planet-cover-scoring/SKILL.md` | 八维打分与 Top 20 入围 |
| `../planet-cover-typography/SKILL.md` | 每条 Prompt 的 Typography + Composition 标题摆位 + Quantified look |

**保留在本技能 references/** 的：

| 文件 | 何时读 |
|------|--------|
| `references/workflow-rules.md` | 深度档指标、确认停顿、先打筛模式、调性、情绪映射、记忆库输出 |
| `references/cover-type-texture-mapping.md` | 质感家族 18 类详表，用于画面形式发散 |
| `references/prompt-delivery-rules.md` | Prompt 必备小节、≤400 词、禁令、终态结构 |
| `references/ip-host-face-turnaround.png` | 若存在，脸·主持参考行必读；缺失则按文字人设兜底 |

**冲突总则**：`skill/<sub>/SKILL.md` 优先于本技能 `references/` 中的同名规则。

## 创意表生成流程

### 1. 文首复述

- 模式 A：复述用户提供的标题数量 N 与主题方向
- 模式 B：复述父技能第三步的行类型配额与 5 个 `脸·主持参考` 标题编号

### 2. 选画面母题与风格轨道

读 **`../planet-cover-visual/SKILL.md`**：

- **七类画面母题**：巨物压迫型 / 地理俯瞰型 / 文明史诗型 / 反差拼贴型 / 手绘纸感型 / 微观特写型 / 强动态瞬间型
- **风格轨道**：每行单选 `lane=punch` 或 `lane=documentary_restrained`；全表 punch 占比 65%–75%
- **主体类型（九类）**：City/Place、Object/Product、Person/Character、Event/Festival、Abstract/Emotion、Existing IP、Data/System、Nature/Ecology、Conflict/Stakes
- **生活真实感**：每行「主体」「视觉锤」须写出 1-3 条可拍证据 + 明确不要的廉价符号
- **强设计概念**：单锤，先减元素

**画面形式**短标签从 `references/cover-type-texture-mapping.md` 18 个质感家族中选；不限制为摄影。

### 3. 生成创意表

**模式 A（独立）**：N×5 行（N ≤ 10）。N 条标题各 5 个变体 V1–V5，组号 `G1`–`G(N×5)`。无脸·主持参考行限制。

**模式 B（被调用）**：50–55 行。T1–T50 各 1 变体 V1，组号 `G1`–`G50`；用户自带行 `GU1`–`GUN`（若有）。

每行字段：组号、标题、创意变体编号、创意变体名、最终标题、【高亮片段】、一句话卖点（可选）、主体、构图、景别、光线、情绪、视觉锤、画面形式（短标签 + 可选 lane 后缀）、推荐优先级、角度脚注、行类型脚注。

### 4. 去重自检

读 **`../planet-cover-table-dedup/SKILL.md`** 校验全表：

- 5 条硬规则：三元组合不重复 / 母题全表 ≤2 行 / 形式去重 ≥10 种 / 相邻三项不同 / 同对象拉差异
- 输出表末 ≤8 行「去重自检」
- 模式 B：用户自带行一并参与去重，高度相似时单独提示但不强制改写

### 5. 字块与可读字规则

读 **`../planet-cover-visual/SKILL.md`**「字块与可读字规则」：

- 画面内仅中文主块 + 英文副块两块可读字
- 中文主块 ≤12 汉字（标点、空格不计入）
- 禁止 Slogan 第三块、角标、水印 URL 等

### 6. 确认停顿

**停止 →** 请用户确认是否采纳创意表全表，或指定改行组号。

## 打分与入围

### 1. 八维打分

读 **`../planet-cover-scoring/SKILL.md`**：对全部创意行逐行打分（点击欲 / 信息密度 / 高级感 / 传播清晰度 / 真实性 / 题画一致度 / 小图可读性 / 目标对齐度）。

### 2. 综合分排序

```
综合分 = 真实性×3 + 高级感×2 + 题画一致度×2
       + 点击欲 + 信息密度 + 传播清晰度 + 小图可读性 + 目标对齐度
```

### 3. 硬性淘汰

- 真实性 ≤3
- 题画一致度 ≤3
- 高级感 ≤2

满足任一即淘汰。

### 4. 入围规则

- 综合分降序取 **Top 20**
- 有效行 ≤20 时全部入围
- 模式 B：用户自带行未进 Top 20 时单列「用户自带保留」区，仍写 Prompt，不挤占 Top 20 槽位

### 5. 确认停顿

**停止 →** 请用户确认入围组号，或书面"采纳默认 Top 20"。

模型打分只作辅助排序；对外发布或站外出图前须人工终审。

## 英文 Prompt 生成

### 0. 视觉风格多样性分配（强制，写 Prompt 前完成）

**禁止**所有入围条使用同一句 Style 描述或同一套光色参数。

1. 读 `../planet-cover-visual/SKILL.md`「视觉风格多样性强制规则」六类分布表
2. 为每条入围组分配一个类别标签，确保分布满足各占比（地理杂志封面 ~15% / 星球纪录片风 ~35% / 编辑拼贴 ~15% / 手绘纸感 ~5% / 纪实克制 ~20% / 自由选配池 ~10%，从 11 种手法中选 ≥2 种且同一手法 ≤2 条）
3. 写每条 `Style & Lighting` 时必须使用对应类别的关键词方向，**禁止**全部条写 "Planet Institute style, cinematic documentary key art"
4. **同一句 Style 描述出现 ≥3 次视为不合格**，须分散
5. 交付时附「视觉风格分布」汇总表（类别 + 条数 + 组号）

### 写 Prompt 前

1. 读 **`references/prompt-delivery-rules.md`**（含禁止事项与必备小节列表）
2. 读 **`../planet-cover-typography/SKILL.md`**（Typography + Composition 标题摆位 + Quantified look）
3. 读 **`../planet-cover-visual/SKILL.md`**（母题、风格轨道、色彩规律、构图硬约束）
4. `脸·主持参考` 行：先读 `references/ip-host-face-turnaround.png`；缺失则按 `prompt-delivery-rules.md` 文字人设兜底并提示补图；禁止换脸

### 每条 Prompt 写作分工（每条独立写全，禁止"多条共用归纳表"）

- **Subject / Style & Lighting / Color Palette / Texture / Composition 主体描述** → `../planet-cover-visual/SKILL.md`
- **Composition 标题摆位 + Typography + Quantified look** → `../planet-cover-typography/SKILL.md`
- **Texture / Material Quality 质感细节** → `references/cover-type-texture-mapping.md`（18 质感家族，每条必须选一个家族写入 Texture 节）
- **Constraints + Negative** → 综合 `../planet-cover-visual/SKILL.md` 禁令 + `references/prompt-delivery-rules.md` 约束

### 硬规则

- **每条 ≤400 英文词**
- 必备小节：Subject / Style / Composition / Lighting / Color Palette / Texture / Typography / Quantified look / Constraints / Negative
- **同条禁止混写** punch 与 documentary_restrained 互斥光色
- 画面短文案 ≤12 汉字（标点不计），与标题字数脱钩
- 仅中文主块 + 英文副块两块可读字
- 禁止：编写多条共用归纳表、`match xxx.jpg` 为主指令、文件名依赖

### 英文副标题

禁止夸大或新增中文未成立卖点；禁止 `shock` / `unbelievable` / `world-changing` 等惊悚空洞词。

## 输出格式（纯文本块）

**禁止使用任何 Markdown 表格语法**。输出格式：

```
============================================================
G1 | T1-V1 | 创意变体名
============================================================
Subject: ...
Style & Lighting: ...
Composition: ...
Color Palette: ...
Texture / Material Quality: ...
Typography (on-image text): ...
Quantified look (no filename dependency): ...
Constraints: ...
Negative: ...

============================================================
G2 | T2-V1 | 创意变体名
============================================================
...
```

每条用 `====` 分隔线隔开。全部 Prompt 写完后再附记忆库摘要。

## 记忆库输出

第六步终态后默认输出，除非用户声明"跳过记忆库"。

结构按 `references/workflow-rules.md`「记忆库输出」：

- 【长期喜好 - 权重上调】
- 【长期排斥 - 权重下调】
- 【本轮新增反馈】
- 【下轮权重摘要】：5–8 条权重句，至少 1 条涉及封面默认比例可调项
- 【禁止写入记忆库的内容】：具体像素、具体色值、"每期都必须"类命令

## 反馈收集

全部交付后询问并记录：

1. 整体满意度 1-5 分？
2. 哪几个组号好？（组号 + 一句原因）
3. 下次怎么调？

将反馈**追加写入** `references/feedback-log.md`，格式：

```
## YYYY-MM-DD HH:MM
- 满意度：N/5
- 亮点：Gx (原因) / Gy (原因)
- 待改进：...
- 下次倾向：...
```
