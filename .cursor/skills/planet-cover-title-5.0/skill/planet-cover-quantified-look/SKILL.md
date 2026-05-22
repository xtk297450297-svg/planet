# Planet Cover Quantified Look（统一量化注入器）

按风格轨道（lane=punch / documentary_restrained）为每条入围 Prompt 生成独立的 Quantified look 小节。每条独立写全，禁止"同前"或共用归纳表。

## 必备项（每条至少包含）

```
- aspect ratio: 16:9
- key light: <方位 + 高度>（如 raked low-angle from upper-left, ~25° elevation）
- fill ratio: <主光与补光的比，如 4:1 / 8:1>
- color temperature: <倾向，如 4200K cool key + 5800K warm rim>
- fog / haze: <强度区间，如 low atmospheric haze / medium volumetric mist>
- depth of field: <浅 / 深 / 大景深 + 主体焦平面>
- saturation cap: <按 lane 写，详见下>
- contrast intent: <按 lane 写，详见下>
```

可按需追加：grain（颗粒）、paper texture（纸感）、scanline、bloom、chromatic aberration（须克制）。

## 双轨写法

### `lane=punch`

- **saturation cap**：写"high saturation, controlled to avoid plastic HDR halo and color spill onto main typography; **not** desaturated"
- **contrast intent**：写"strong print contrast, deep shadow toe + bright highlight rolloff; complementary color block separation"
- **配套**：高饱和互补（teal/amber、blue/orange、black/gold 等）；深底 + 暖亮主字或互补点染
- **禁止**：plastic HDR halo、过锐微对比、无知识落点的情绪化饱和

### `lane=documentary_restrained`

- **saturation cap**：写"restrained chroma but credible material color; main typography stays separated from background"
- **contrast intent**：写"clear light ratio with believable mid-tones; **not** a full gray wash"
- **配套**：材质可信、光比清楚；拒绝廉价霓虹、赛博 HUD
- **禁止**：全图灰泥、主字吞进背景、无层级

**同条禁止混写**两套互斥光色指令。轨道选定后，色彩与饱和度只写与该轨一致的一套。

## 统一气质参考（单条内化，不得整段复制）

下列为通用默认倾向；**单条 Prompt 仍须写出本条专属的**主光方位、景深、色温、雾化、颗粒与对比，**不得**整段复制下文而不结合该行构图 / 景别 / 情绪 / 视觉锤。**须与本条 lane 一致**。

- **首读性**：缩略图 0.5–1 秒内可识别主字与主形；**单主认知**，避免多 slogan、多窗等权并列抢戏（除非创意行 `画面形式` 明确为多窗拼贴且主次已写清）。
- **构图主次**：主标题块与地理 / 工程主体主次分明；允许对角动能、巨物尺度、稳定中轴、航拍对切之一为主策略，须与 `Composition` 一致。
- **雾化与颗粒**：雾 / 烟 / 体积光按题材给低到高区间，须服务纵深而非糊字；胶片 / 纸纹颗粒给轻度区间即可。
- **字块**：中文主块允许书法 / 美术字 / 凝练无衬线等；**压屏主导**（约 45%–65% 视觉权重） + **缩略图可辨**；**禁止**假顶栏、信息流顶栏装饰、赞助 ticker、底部 logo 排（详见 `../planet-cover-platform-rules/SKILL.md` §3）。
- **英文副线**：只做 secondary，**不得**引入中文未成立的夸大信息。

## 双行主标与层级（与 `../planet-cover-platform-rules/SKILL.md` §3 对齐）

- 中文主块若断为两行：行间主笔字高差异建议 **≤20%–32%**，两行仍属同一 primary，避免第二行像副标题。
- 英文副块相对中文：面积 / cap-height / 不透明度综合约为中文主块的 **35%–55%**（与 `../planet-cover-typography/SKILL.md` 取严）。

## 第六步执行硬规则

1. **禁止**编写或粘贴"多条共用的 look 批量归纳表"、"同一套 look 只写一次再套写全批"类块；每条入围 Prompt 各自写满本节必备项。
2. 可**内心对照**本技能区间，**不得**把本文整段当模板粘进每条 Prompt 造成无信息重复。
3. 选题真实性、机构调性（`../planet-cover-tone-guard/SKILL.md`）、可读字与禁令（`../planet-cover-platform-rules/SKILL.md`）**始终优先**于任何"流量技巧"。
4. **禁止**把文件名当作主画面指令（如 "match xxx.jpg"）；可在脚注写"读图自 references/ 下运营提供的某样张"，正文不得以 match 为主指令。

## 输出示例（lane=punch）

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

## 输出示例（lane=documentary_restrained）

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