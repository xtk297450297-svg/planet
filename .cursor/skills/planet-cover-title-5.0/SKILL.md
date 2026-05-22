---
name: planet-cover-title-5.0
description: >-
  Planet Cover Title **5.0**：星球研究所式地理/科普短视频标题与封面文案包。深度档唯一流程：50 标题 → 自动封面方向配额 → 50 行创意表 → 八维打分 Top 20 → 英文 Prompt；终态为 Markdown 大表 + Prompt，不出图、不提供本机出图脚本。专放分流 10〔专业向〕+ 40〔放飞向〕；用户自带标题 U1–UN（N ≤ 5）作为主流程一部分；7 个 sub-skill（评分 / Quantified look / Typography / 画面硬规则 / 调性 / 去重 / 反推）按相对路径 `skill/<name>/SKILL.md` 加载，不作为 Cursor 全局 skill 自动注册。
  触发（中文为主，命中即走本技能）：50 标题、五十条标题、T1–T50、深度档、封面文案包、创意表、打分 Top20、星球研究所、研究所风、地理科普、科学科普、纪录片风、人文地理、短视频、封面标题、主标题、海选标题、批量标题、Markdown 大表、英文 Prompt 包、Planet Cover Title 5.0、planet-cover-title-5.0。
  English gist: Planet-style **50-title** cover **copy** workflow, sub-skill orchestrated, default split **10 pro / 40 free**, user-supplied titles U1–UN integrated; **no bundled image API**; full Markdown + English prompts.
  Requires stepwise confirmation after step 1 extraction, titles, creative table, and scoring unless the user explicitly authorizes a one-pass workflow.
---

# Planet Cover Title 5.0

> **【版本锁】** planet-cover-title 系列的所有修改一律落在 **`planet-cover-title-5.0/`**。模糊指代（"那个 skill / 标题 skill"）默认走 5.0。

## 定位

服务地理 / 科学 / 人文纪录片向短视频，产出中文标题、封面创意表、英文生图 Prompt。机构级科普调性优先，禁止营销号感。

本技能只交付 Markdown 与 Prompt；不调用出图 API/CLI，不写 `OPENAI_API_KEY`、`baoyu-image-gen` 或本机出图步骤。

## 整包内权威与计字（不依赖外 skill）

下列只在 **本技能目录** 内闭环，执行时勿与第二步标题、第六步图内字混用口径。

| 对象 | 硬规则所在 | 计字 / 条数要点 |
|------|-------------|-----------------|
| **第二步主标题 `T1`–`T50`** | `references/title-rules.md`（**5.0 标题硬规则唯一权威**，含反例库 + 调性档位 + 句式工具箱）+ `skill/planet-cover-tone-guard/SKILL.md`（逐条审稿 + 去 AI 味） | 每条 **≤20 字（含标点）**，**允许超标 ≤2 条**至 **<30 字** 红线兜底；**专放分流**默认 **10〔专业向〕+ 40〔放飞向〕**（`T1`–`T10` / `T11`–`T50`）；问号 ≥30% / 感叹号 ≥20%、高传播结构、宽禁区、五打法句式池见 `tone-guard` / `title-rules`；**禁区 PASS 后**须按 `tone-guard` 跑 **「去 AI 味」五维 + Humanity 表**（见子技能） |
| **第四步母题 / lane / 主体类型** | `skill/planet-cover-prompt-reverse/SKILL.md` | 七类母题、`lane=punch` / `documentary_restrained`、**主体九类**与生活真实感等**以本子技能为唯一权威** |
| **第四步画面体量 / 图内可读字** | `skill/planet-cover-platform-rules/SKILL.md` | **图内中文主块 ≤12 汉字**，标点、空格**不计入**；与第二步标题字数**完全脱钩** |
| **第六步 Typography / 画面短文案** | `skill/planet-cover-typography/SKILL.md` | 同上 **≤12 汉字（标点不计）**；两元字块、可选 ZONE |
| **质感家族与去重** | `references/cover-type-texture-mapping.md` + `skill/planet-cover-table-dedup/SKILL.md` | 质感表负责家族发散；**硬去重**以 `table-dedup` 为准；与母题 / lane 冲突时 **先服从 `prompt-reverse` 子技能** |

**冲突总则**：同一主题下 **`skill/<sub>/SKILL.md` 与子技能内引用** 优先于本包 `references/` 中带「旧入口」「保留作旧入口」说明的文件（父技能表末「保留作旧入口」表已列文件名）。

## 触发词

| 类型 | 示例说法 |
|------|----------|
| 数量与档位 | `50 标题`、`五十条标题`、`T1`～`T50`、`深度档`、本技能名 **`Planet Cover Title 5.0`** / **`planet-cover-title-5.0`** |
| 交付形态 | `只要方案不要出图`、`无出图`、`不要本机出图`、`不要本地出图`、`Markdown 大表`、`英文 Prompt 包`、`创意表`、`打分`、`Top 20` |
| 风格与选题 | `星球研究所`、`研究所风`、`地理科普`、`科学科普`、`纪录片风`、`人文地理`、`知识型短视频` |
| 封面用语 | `封面标题`、`主标题`、`封面文案` |
| 流程口语 | `海选标题`、`批量标题`、`继续`（在已走本流程上下文下仍按本技能续步） |

**不误触：** 用户明确要 **本机/接口出图**、或只要 **单张封面一条 Prompt** 且不跑 50 标题全流程时，改用仓库内 **`cover-openai-image2-master`**（带出图路径）或 **`baoyu-image-gen`** 等，不在本技能里写 API 步骤。

## Sub-skill 引用表（5.0 编排核心）

本技能为编排骨架，规则细节全部沉到 sub-skill。**步内调用即按需打开 sub-skill 的 SKILL.md**；不在本技能复述其规则。

**加载方式（嵌套 sub-skill）**：本技能的 7 个 sub-skill **嵌套**在 `skill/` 子目录下，**不**作为 Cursor 全局 skill 自动注册。父技能调用时**必须**用 Read 工具按**相对路径** `skill/<sub-skill-name>/SKILL.md` 打开（不要用 skill 名字调用，否则找不到）。所有相对路径均以本技能根目录 `.cursor/skills/planet-cover-title-5.0/` 为基准。

| Sub-skill 路径（相对于本技能根） | 调用时机 |
|-----------------------------------|---------|
| `skill/planet-cover-tone-guard/SKILL.md` | 第二步标题逐条审、**第二步草案禁区 PASS 后的去 AI 味检查**、第六步英文副标题终审；`热点采纳` 表供复核（**第一步不 Read** 本子技能） |
| `skill/planet-cover-platform-rules/SKILL.md` | **第四、五、六步**画面与可读字硬规则（**第二步**不调用） |
| `skill/planet-cover-prompt-reverse/SKILL.md` | 第四步选画面母题与风格轨道；**主体类型 / 生活真实感 / 强设计概念**；第六步写 Style/Composition；用户提交对标图反向分析 |
| `skill/planet-cover-table-dedup/SKILL.md` | 第四步创意表交付前 |
| `skill/planet-cover-scoring/SKILL.md` | 第五步打分与 Top 20 |
| `skill/planet-cover-quantified-look/SKILL.md` | 第六步每条 Prompt 的 `Quantified look` 段 |
| `skill/planet-cover-typography/SKILL.md` | 第六步每条 Prompt 的 `Typography` + `Composition` 标题摆位段；**可选 ZONE 空间合同** |

**保留在本技能 references/** 的（**未**提升为 sub-skill）：

| 文件 | 何时读 |
|------|--------|
| `references/workflow-rules.md` | 任务开始：深度档指标、确认停顿、第一步字段、记忆库输出 |
| `references/title-rules.md` | **5.0 标题硬规则唯一权威**。第二步：字数 ≤20（超标 ≤2 至 29）、专放分流（10+40）、问号 ≥30% / 感叹号 ≥20%、句式量化自检、批次多样性、永不解禁红线、宽禁区、五打法句式池入口、往期体映射、8 类反例、调性档位 A/B/C/D、钩子句式工具箱、主体配比 |
| `references/cover-type-texture-mapping.md` | 第四步：质感家族 18 类详表（去重硬规则的执行细节由 `skill/planet-cover-table-dedup/SKILL.md` 承担） |
| `references/prompt-delivery-rules.md` | 第六步：≤400 词、必备小节、终态 Markdown 字段、多素材工作流（Typography/Composition/Quantified look 已迁出到 sub-skill） |
| `references/first-step-template.md` | 第一步输出：字段模板（含【热点与舆论场快照】【第二步标题策略】） |
| `references/往期文案/title-content-mapping.md` | 用户附带往期口播/标题池或对齐机构历史标题体时必读 |
| `references/ip-host-face-turnaround.png` | 若存在，`脸·主持参考` 行必须读；缺失则按 `prompt-delivery-rules.md` 文字人设兜底 |

可选脚本：

- `scripts/check_titles.py`：校验标题数量与字数，也可校验创意表字段、打分表与 Top 20 数量。在**本技能根目录**下执行。示例：`python scripts/check_titles.py output.md --mode auto --limit 20 --expected 50`（5.0 默认硬上限 20；脚本仍接受 29 用于校验超标 ≤2 条豁免段或更早版本的产物）。

## 七步流程编排

**约定**：下表中 `references/X` 指 `references/X`（本技能根下）；`skill/X` 指 `skill/X/SKILL.md`（嵌套 sub-skill，按相对路径 Read 加载）。

| 步 | 名称 | 关键 sub-skill / reference | 停顿 |
|----|------|-----------------------------|------|
| 1 | 文案重点提取 + 热点快照 | `references/workflow-rules.md` + `references/first-step-template.md` + `references/title-rules.md`（红线与禁区对齐热点表） | **必停** |
| 2 | 50 标题（专放分流 10+40） | `references/title-rules.md` + `skill/planet-cover-tone-guard`（逐条审 + **去 AI 味** + **五打法句式池**） | **必停** |
| 3 | 方向权重自动分配 | 本步规则内嵌（见下） | 可选 |
| 4 | 创意表 50 行 | `references/cover-type-texture-mapping.md` + `skill/planet-cover-prompt-reverse`（母题/轨道/**主体九类·生活真实感·强设计概念**）+ `skill/planet-cover-platform-rules` + `skill/planet-cover-table-dedup` | **必停** |
| 5 | 八维打分 + Top 20 | `skill/planet-cover-scoring` | **必停** |
| 6 | 英文 Prompt + 终态 Markdown | `references/prompt-delivery-rules.md`（结构）+ `skill/planet-cover-typography`（**可选 ZONE**）+ `skill/planet-cover-quantified-look` + `skill/planet-cover-prompt-reverse` + `skill/planet-cover-platform-rules` + `skill/planet-cover-tone-guard`（副标审） | — |
| 7 | 审美记忆库 | `references/workflow-rules.md`「记忆库输出」 | — |

**第一、二、四、五步是必须用户确认的停顿点。** 未获确认不得进入下一关键步骤；一次性交付全链路只能在用户书面授权后执行，并须复述授权。

## 第一步：文案重点提取

1. 读 `workflow-rules.md` + `first-step-template.md`。若用户附带或要求对齐 `references/往期文案/`，同时读 `references/往期文案/title-content-mapping.md`，将 **P0 引入 / 出片名行 / 收束**与【金句/关键词】对齐。
2. 完成【开头与结尾精华】【中段专名→人话对照】并写出**核心主题**、**副主题**、**可扩展话题**、**情绪基调**与【金句/关键词】草案（**每条关键词须附一句稿内上下文短注**，见 `first-step-template.md` 表格版式；禁止裸词列表）后，**于本步内**以上述内容为检索锚点，调查与本期相关的互联网**热搜/热点话题/活跃网络用语**。
3. 对检索到的热搜/话题/梗条目，按 **`references/workflow-rules.md`**「热点与舆论场快照」边界与 **`references/title-rules.md`**「永不解禁红线」逐条标注 **采纳 / 慎用 / 弃用**（口径可与 `skill/planet-cover-tone-guard/SKILL.md` 内 **「【热点与舆论场快照】采纳判定」** 小节、轨道 **热点采纳** 对照表一致，**本步不 Read** `planet-cover-tone-guard` 全文），写入 **【热点与舆论场快照】**。用户书面禁止外网检索或环境不可达时，本小节写「未执行外网检索」。
4. 输出并等待确认：核心主题、开头与结尾精华、中段专名→人话对照、副主题、可扩展话题、情绪基调、热点与舆论场快照、金句/关键词、标题字数上限、**账号身份**、第二步标题策略、发布目标、系列与档期、联投方、上线后复盘、用户关系、观众收益、情绪→表达策略、审美记忆库。

**停止 →** 请用户确认第一步字段是否采纳或需改（含【热点与舆论场快照】）。

## 第二步：标题产出

1. **【强制首读】** 读 `references/title-rules.md`（**5.0 标题硬规则唯一权威**：字数 ≤20 / 超标 ≤2 至 29、专放分流 10+40、问号 ≥30% / 感叹号 ≥20%、句式量化自检、批次多样性、永不解禁红线、宽禁区、五打法句式池入口、往期体映射、**8 类反例、调性档位 A/B/C/D、钩子句式工具箱、主体配比**）。
3. 根据题材判定调性档位（A 史诗 / B 段子科普 / C 神秘反差 / D 诗意趣味），按 `title-rules.md` 中该档位的主轴、轻网梗策略、句式偏好配置参数。
4. 若第一步含审美记忆库，先用 3–5 条转写为标题采样权重提示。
5. 输出恰好 50 条互不相同主标题，连续编号 `T1`–`T50`，按 `title-rules.md` § 字数与标点（**默认 ≤20，超标 ≤2 至 29**）。
6. 读 **`skill/planet-cover-tone-guard/SKILL.md`** 逐条审：T1–T10 用轨道 `专业向`、T11–T50 用轨道 `放飞向`（默认配置）；FAIL 条须在交付前替换。
7. 同一 **`skill/planet-cover-tone-guard/SKILL.md`**：对拟交付 50 条执行 **「去 AI 味检查」**（五维改写抓手 + **Humanity 表** 打分）；交付中须可见 **`去AI味: n/5`**（逐条或附汇总表）。**〔专业向〕**不强制追满 5 分，以子技能「轨道适用」为准；禁区仍高于人味。
8. **专放分流**：恰 10〔专业向〕+ 40〔放飞向〕（默认 T1–T10 / T11–T50）；附**〔放飞向〕编号清单**。
9. **按 `title-rules.md` § 第二步交付自检清单逐条核查**（字数 / 问号 / 感叹号 / 数字 / 拟人 / 主体显形 / 死梗 / 主体配比 / "没有这条 X" 骨架 / 8 类反例）。
10. 交付形态：**Markdown 表 + 可复制纯文本块**双形态。
11. 不做八维打分，不输出封面方向、创意表或 Prompt。

**停止 →** 请用户确认是否采纳 `T1`–`T50`，或指定保留 / 重写编号。

## 第三步：方向权重自动分配

1. 仅在第二步标题获确认后执行；不向用户逐条征询。
2. 结合选题情绪、记忆库权重与默认配额，自行生成 50 行的行类型分配。
3. 默认 `脸·主持参考` 恰好 5 行（10%），其余 45 行为 `机构·*`。第七步记忆库可在 8%–12% 内微调，必须合计 50。
4. 输出【封面方向摘记】、【本批行类型配额表】、【与人脸行绑定的标题编号】。

可选 **停止 →**；若不停，第四步文首必须复述配额表关键数字。

### 第三步 → 第四步交接（询问用户自带标题）

第三步「行类型配额表」输出后、进入第四步之前，**必须**执行以下停顿：

**【询问用户】**：「除 `T1`–`T50` 之外，你是否有自己想要的标题方向？
- 没有 → 回复「无」/「继续」，直接进第四步
- 有 → 按以下格式提交（每条一行，**1–5 条**）：
    `U1: 你的标题1`
    `U2: 你的标题2`
    ...
」

**用户自带标题硬规则**：详见 `references/title-rules.md` § 用户自带标题 U1–UN（数量 ≤5、字数 ≤29、不卡红线/禁区、跑 Humanity 表作参考、与事实矛盾时口头提示一次后并入、不计入 10+40 分流配额、编号 U1–UN / 创意行 CU1–CUN / 组号 GU1–GUN）；审稿轨道见 `skill/planet-cover-tone-guard/SKILL.md` 轨道 `用户自带`。

**停止 →** 等待用户回复「无」/「继续」或 `U1–UN` 列表后才能进第四步。

## 第四步：创意表

1. 读 **`skill/planet-cover-prompt-reverse/SKILL.md`**（模式 A）选画面母题与风格轨道（`lane=punch` / `lane=documentary_restrained`，全表 punch 占比宜 65%–75%）；写每行「主体 / 视觉锤」时落实该文件内 **主体类型（九类）映射**、**生活真实感（可拍证据 + 禁止廉价符号）**与 **强设计概念（单锤、可减元素）**。
2. 文首复述第三步行类型配额与 5 个 `脸·主持参考` 标题编号。
3. 输出 **50 行（T1–T50，组号 `G1`–`G50`）** + **0–N 行（U1–UN，组号 `GU1`–`GUN`，N ≤ 5）**，共 50–55 行；每个标题一套 V1。
   - `Gi = Ti-V1`（i = 1..50）
   - `GUj = Uj-V1`（j = 1..N）
   - 用户自带行（GU*）的 **行类型** 由本技能根据该标题语义自行选择（不占第三步固定配额，作为「用户自带追加行」），并在「行类型脚注」标注 `用户自带·追加`
4. 每行字段：组号、标题 Ti、创意变体编号、创意变体名、最终标题、【高亮片段】、一句话卖点（可选）、主体、构图、景别、光线、情绪、视觉锤、**画面形式**（短标签 + 可选 lane 后缀）、推荐优先级、角度脚注、行类型脚注。
5. **画面形式**短标签：从 `cover-type-texture-mapping.md` 18 个质感家族中选；不限制为摄影。
6. 行类型脚注必须与第三步配额完全一致；`脸·主持参考` 行须让主持人与场景叙事自洽。
7. 读 **`skill/planet-cover-table-dedup/SKILL.md`** 校验全表去相似（5 条硬规则 + 相邻三项不同 + 跨家族分布），输出表末**≤8 行**「去重自检」。**用户自带行（GU\*）一并参与去重检查**，若与现有 50 行高度相似须在「去重自检」段单独提示，但**不强制改写**（用户审美优先）。
8. 读 **`skill/planet-cover-platform-rules/SKILL.md`** §1–§5 校验画面体量与可读字硬规则。

**停止 →** 请用户确认是否采纳创意表全表，或指定改行组号。

用户启用「先打筛后交付模式」时，按 `workflow-rules.md` 执行：内部仍完整生成第四步全表，然后直接输出第五步，并附完整创意表备查。

## 第五步：创意方案打分与入围

1. 读 **`skill/planet-cover-scoring/SKILL.md`**：对第四步已确认的 50 行逐行八维打分、应用硬淘汰、按综合分降序排序。
2. 输出排序表、淘汰标注、入围组号列表（默认 Top 20，有效行不足 20 则全入）。
3. 模型打分只作辅助排序；对外发布或站外出图前须人工终审。

**停止 →** 请用户确认入围组号，或书面"采纳默认 Top 20"。

## 第六步：英文 Prompt + 终态 Markdown

1. 读 `prompt-delivery-rules.md`（含「第六步禁止事项」与必备小节列表，**Typography/Composition/Quantified look 章节已迁至 sub-skill**）。
2. 仅对第五步已确认的入围组写 Prompt。
3. **每条 Prompt 写作分工**（**每条独立写全**，禁止"多条共用 look 归纳表"或"同前"）：
   - **Subject / Style & Lighting / Color Palette / Texture / Composition 主体描述** → 读 `skill/planet-cover-prompt-reverse/SKILL.md`（模式 A：母题、风格轨道、色彩规律、构图硬约束）
   - **Composition 标题摆位 + Typography (on-image text)** → 读 `skill/planet-cover-typography/SKILL.md`（含可选 **ZONE** 写法，仍须满足仅中文主 + 英文副两元可读字）
   - **Quantified look (no filename dependency)** → 读 `skill/planet-cover-quantified-look/SKILL.md`
   - **Constraints + Negative** → 综合 `skill/planet-cover-platform-rules/SKILL.md` 禁令 + `skill/planet-cover-tone-guard/SKILL.md` 调性
4. **每条英文 Prompt ≤400 英文词**；必备小节齐全（Subject / Style / Composition / Lighting / Color Palette / Typography / Quantified look / Constraints / Negative）。
5. **`脸·主持参考`** 行：先读 `references/ip-host-face-turnaround.png`；缺失则按 `prompt-delivery-rules.md` 文字人设兜底并提示补图；禁止换脸。
6. **英文副标题**：读 **`skill/planet-cover-tone-guard/SKILL.md`**（轨道 `Prompt 副标`）终审，禁止夸大或新增中文未成立卖点。
7. **用户自带行（`CU1`–`CUN`）**：与 T1–T50 入围组同等处理写 Prompt；若该行在第五步「人工终审」时被用户主动剔除，则跳过。
8. Prompt 全部写完后，输出终态 Markdown 大表 + 完整英文 Prompt（字段见 `prompt-delivery-rules.md`「终态 Markdown」）。

用户书面"只要 Prompt 不要终态表"时可豁免终态大表，并须在文首复述。

## 第七步：审美记忆库

第六步终态后默认输出，除非用户书面"跳过记忆库"。

只沉淀喜好、排斥、本轮反馈与下轮先验权重；禁止写成精确规格单。记忆权重始终低于本期事实、画面与可读字硬规则、标题字数与机构/SKILL 硬规则。

输出结构与措辞按 `workflow-rules.md`「记忆库输出」执行。
