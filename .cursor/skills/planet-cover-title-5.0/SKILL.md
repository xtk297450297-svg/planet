---
name: planet-cover-title-5.0
description: >-
  Planet Cover Title **5.0**：星球研究所式地理/科学/人文纪录片短视频封面标题与文案包。全流程：文案分析 → 方向权重 → 50 标题 → 创意表 → 八维打分 Top 20 → 英文 Prompt。仅需标题时自动跳过封面步骤；自带标题生成封面请用 /planet-cover-image-generator。触发词：批量生成标题、生成标题、50个标题、50 标题、T1–T50、深度档、全流程、标题。
  English: Planet-style documentary short-video cover title & copy package. Full workflow: copy analysis → 50 titles → creative table → scoring Top 20 → English prompts. Use /planet-cover-image-generator for cover-only with your own titles.
---

# Planet Cover Title 5.0

> **【版本锁】** planet-cover-title 系列的所有修改一律落在 **`planet-cover-title-5.0/`**。模糊指代（"那个 skill / 标题 skill"）默认走 5.0。

## 定位

服务地理 / 科学 / 人文纪录片向短视频，产出中文标题、封面创意方案、英文生图 Prompt。机构级科普调性优先，禁止营销号感。

本技能只交付纯文本方案；不调用出图 API/CLI，不写 `OPENAI_API_KEY` 或本机出图步骤。

## 使用场景

| 你想要 | 该怎么做 |
|--------|----------|
| **只要标题**（提交文案 → 50 标题） | 直接发文案 + 说「生成标题」/「批量生成标题」。走完标题后自动停止。 |
| **只要封面**（用自己的标题生成 Prompt） | 用 `/planet-cover-image-generator` 或说「生成封面」。提交 N 条标题（≤10），每条出 5 个封面方案。 |
| **全流程**（文案 → 标题 → 封面） | 发文案 + 说「全流程」。走完标题后会问你有没有自有标题要追加。 |

## 触发词

| 类型 | 示例说法 |
|------|----------|
| 标题入口 | `批量生成标题`、`生成标题`、`50个标题`、`50 标题`、`标题`、`T1`～`T50`、`深度档` |
| 全流程入口 | `全流程`、本技能名 **`Planet Cover Title 5.0`** / **`planet-cover-title-5.0`** |
| 风格与选题 | `星球研究所`、`研究所风`、`地理科普`、`科学科普`、`纪录片风`、`人文地理` |

**不误触：** 用户要 **生成封面 / 批量生成封面 / 标题prompt** 时，由 `/planet-cover-image-generator` 承接。用户要**单张封面一条 Prompt** 且不跑全流程时，改用仓库内 `cover-openai-image2-master` 或 `baoyu-image-gen`。

## 全局硬规则（标题 + 封面共用）

| 对象 | 规则来源 | 要点 |
|------|----------|------|
| **主标题字数** | `skill/planet-cover-title-generator/references/title-rules.md` | 每条 ≤20 字（含标点），超标 ≤2 条至 <30 红线 |
| **专放分流** | 同上 | T1–T10〔专业向〕+ T11–T50〔放飞向〕 |
| **画面可读字** | `skill/planet-cover-visual/SKILL.md` | 中文主块 ≤12 汉字，标点不计；仅中英两块 |
| **调性** | `skill/planet-cover-tone-guard/SKILL.md` | 机构级克制，知识可信，禁止营销号感 |

**冲突总则**：同一主题下 **`skill/<sub>/SKILL.md`** 优先于各子技能内的 `references/` 文件。

## Sub-skill 引用表

本技能为编排骨架。标题子技能**嵌套**调用（Read 按相对路径加载）；封面子技能为**独立 skill**（直接调用或用 Read 加载）。

| Sub-skill 路径 | 何时调用 |
|----------------|---------|
| `skill/planet-cover-title-generator/SKILL.md` | 第三步：生成 50 标题（嵌套子技能，Read 加载） |
| `skill/planet-cover-image-generator/SKILL.md` | 第五步：生成封面方案（独立技能，直接调用或 Read 加载） |

**底层子技能（被上述两个子技能引用，父技能不直接调用）**：

| Sub-skill 路径 | 职责 |
|----------------|------|
| `skill/planet-cover-tone-guard/SKILL.md` | 标题逐条审稿 + 去 AI 味 |
| `skill/planet-cover-visual/SKILL.md` | 画面母题 / 轨道 / 主体九类 / 字块规则 |
| `skill/planet-cover-scoring/SKILL.md` | 八维打分与 Top 20 |
| `skill/planet-cover-table-dedup/SKILL.md` | 创意表去重 |
| `skill/planet-cover-typography/SKILL.md` | Typography + Quantified look |

**可选脚本**：

- `skill/planet-cover-title-generator/scripts/check_titles.py`：校验标题数量与字数。在本技能根目录下执行：`python skill/planet-cover-title-generator/scripts/check_titles.py output.txt --mode auto --limit 20 --expected 50`

## 完整流程（四步）

| 步 | 名称 | 关键操作 | 停顿 |
|----|------|----------|------|
| 1 | 文案分析 | 头尾精华 + 专名人话化 + 热点快照 + 账号身份等 | **必停** |
| 2 | 方向权重 | 脸·主持参考 5 行（10%）+ 机构·* 45 行 | 可选 |
| 3 | 50 标题 | 调用 `skill/planet-cover-title-generator/SKILL.md` | **必停** |
| 4 | 询问 U | 除 T1–T50 外是否有自带标题？（仅全流程） | **必停** |
| 5 | 封面方案 | 调用 `skill/planet-cover-image-generator/SKILL.md`（模式 B） | 创意表后停、打分后停 |

**仅标题模式**：走第 1–3 步后停止。跳过第 4–5 步，不询问 U1–UN。

**第一、三、五步是必须用户确认的停顿点。** 未获确认不得进入下一步；一次性交付全链路只能在用户书面授权后执行。

---

## 第一步：文案分析

1. 读 **`skill/planet-cover-title-generator/references/workflow-rules.md`** + **`skill/planet-cover-title-generator/references/first-step-template.md`**。若用户附带或要求对齐往期文案，同时读 **`skill/planet-cover-title-generator/references/往期文案/title-content-mapping.md`**。
2. 完成【开头与结尾精华】【中段专名→人话对照】并写出**核心主题**、**副主题**、**可扩展话题**、**情绪基调**与【金句/关键词】草案（**每条关键词须附一句稿内上下文短注**，见 `first-step-template.md` 表格版式；禁止裸词列表）。
3. 以上述内容为检索锚点，调查与本期相关的互联网**热搜/热点话题/活跃网络用语**。对检索结果逐条标注 **采纳 / 慎用 / 弃用**（以 `workflow-rules.md`「热点与舆论场快照」边界 + `skill/planet-cover-title-generator/references/title-rules.md`「永不解禁红线」为准），写入 **【热点与舆论场快照】**。用户书面禁止外网检索或环境不可达时，本小节写「未执行外网检索」。
4. 输出并等待确认：核心主题、开头与结尾精华、中段专名→人话对照、副主题、可扩展话题、情绪基调、热点与舆论场快照、金句/关键词、标题字数上限、**账号身份**、第二步标题策略、发布目标、系列与档期、联投方、上线后复盘、用户关系、观众收益、情绪→表达策略、审美记忆库。

**停止 →** 请用户确认第一步字段是否采纳或需改（含【热点与舆论场快照】）。

---

## 第二步：方向权重分配

仅在第一步确认后执行；不向用户逐条征询。

1. 结合选题情绪、记忆库权重与默认配额，自行生成行类型分配。
2. 默认 `脸·主持参考` 恰好 5 行（10%），其余 45 行为 `机构·*`。审美记忆库可在 8%–12% 内微调，必须合计 50。
3. 输出【封面方向摘记】、【本批行类型配额表】、【与人脸行绑定的标题编号】。

可选 **停止 →**；若不停，第三步文首必须复述配额表关键数字。

---

## 第三步：标题生成

调用嵌套子技能 **`skill/planet-cover-title-generator/SKILL.md`**（Read 加载，按其中流程执行）。

子技能会：
1. 读 title-rules → tone-guard → 判定调性档位 → 生成 50 标题
2. 逐条审稿 + 去 AI 味 + 句式自检
3. 输出纯文本块：T1–T50 + 自检摘要 + 去 AI 味均分

**停止 →** 请用户确认是否采纳 `T1`–`T50`，或指定保留 / 重写编号。

**仅标题模式**：确认后直接进入反馈收集（见末尾），跳过第四、五步。

---

## 第四步：询问用户自带标题

仅**全流程模式**执行。标题确认后，**必须**停顿询问：

**【询问用户】**：「除 `T1`–`T50` 之外，你是否有自己想要的标题方向？
- 没有 → 回复「无」/「继续」，直接进封面生成
- 有 → 按以下格式提交（每条一行，**1–5 条**）：
    `U1: 你的标题1`
    `U2: 你的标题2`
    ...
」

**用户自带标题硬规则**（详见 `skill/planet-cover-title-generator/references/title-rules.md` § 用户自带标题）：
- 数量 ≤5
- 字数 ≤20（超标 ≤2 至 29）
- 不卡红线/禁区
- 跑 Humanity 表作参考，0 分允许保留
- 与事实矛盾时口头提示一次后并入
- 不计入 10+40 分流配额
- 编号 U1–UN / 创意行 CU1–CUN / 组号 GU1–GUN

**停止 →** 等待用户回复「无」/「继续」或 `U1–UN` 列表后才能进第五步。

---

## 第五步：封面方案生成

调用独立技能 **`planet-cover-image-generator`**（或 Read `skill/planet-cover-image-generator/SKILL.md` 按模式 B 执行）。

传入：
- 已确认的 T1–T50 标题列表
- 用户自带标题 U1–UN（若有）
- 方向权重配额
- 第一步全部字段

封面子技能会按模式 B 执行：创意表（50–55 行）→ 去重 → 八维打分 Top 20 → 英文 Prompt → 记忆库。

**停顿：** 创意表后确认一次，打分后确认一次。

---

## 反馈收集

全部流程结束后询问并记录：

1. 整体满意度 1-5 分？
2. 哪几条标题/哪个组号的封面好？
3. 下次怎么调？

将反馈**追加写入** `skill/planet-cover-title-generator/references/feedback-log.md`（标题部分）和/或 `skill/planet-cover-image-generator/references/feedback-log.md`（封面部分）。

---

## 输出总则

**禁止使用任何 Markdown 表格语法**（`| col1 | col2 |`）。所有交付物为纯文本块。标题一条一行，Prompt 用分隔线隔开。
