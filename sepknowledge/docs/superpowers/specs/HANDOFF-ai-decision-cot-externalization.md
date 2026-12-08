# 让 AI 自主决策做方案 · 深化接力包（HANDOFF）

> 新会话读这一个文件即可接手，不用回溯原对话。
> 生成：2026-07-22。项目根：`/Users/cuizhaoming1/Documents/trae_projects/sepknowledge`

## 一、这个方向要解决什么（PM 原话精神）

**决策过程比结果更该留痕。** 不要只记"做了什么方案"，要记整条思维链：
1. **为什么这个需求做这个方案**（选它、排除别的，各自的理由）
2. **为什么这个方案必须让产品确认**（哪一步、什么盲区/风险逼出了"必须人拍板"）
3. **为什么没收敛住**（3 轮 loop 卡在哪、分歧的根因是什么）

这是 **CoT 外化论文思想**在"方案决策"环节的延伸——现有外化只记了 draft 的"判类型/架构归属"，方案层和闸门层的 why 还没外化。

## 二、现状（已落地 vs 缺口）

**已有的 reasoning 外化机制**（可复用，别重造）：
- draft 阶段：`docs/prd/<id>/draft/v{n}.reasoning.md`，schema 四字段 `decision/why/alt-rejected/confidence`（见 `common/templates/prd-draft-template.md` 「推理轨迹」段 + `common/skills/draft-pipeline/SKILL.md:55`）。已 live（PRD-2026-003 有 v1/v2.reasoning.md 实例）。
- design 阶段：`docs/prd/<id>/design/<需求名>.reasoning.md`——**已声明但 schema 基本空**（`solution-design/SKILL.md:66` 只说"复用 draft 的文件式机制，file:line 只进这里"，没定要记哪些 why）。

**三个缺口（本方向要补的）**：
1. **方案选择的 why 没结构化**：solution-design 五段证据链记了"现状→gap→改造→影响面→失效自审"（`solution-design/SKILL.md:22-45`），但"为什么选这个改造方案、排除了哪些候选、为什么"没有专门字段。→ 要给 design.reasoning.md 定 schema。
2. **"为什么必须产品确认"没留痕**：现在标 `🔧待产研确认` 只有结论。哪个盲区/风险/资损点逼出的"必须人确认"，没记。→ 每个交人确认的点要带"确认触发原因"。
3. **"为什么没收敛"没沉淀**：`solution-design/SKILL.md:52-56` 的 3 轮 loop，达上限交人，但"卡在哪、判定层还是方案层、分歧根因"没落盘，同类需求下次还卡。→ 不收敛要记"收敛失败诊断"，且这应回流成规则（联动 rule-learning/rule-graduation）。

## 三、三个薄弱点（原对话讨论出的，PM 认可，可一起推进）

1. **对抗独立性存疑**：判定对抗和主判定用同一套 codegraph+KB，知识本身盲区会让两边一起瞎。考虑异源验证（强制裸 grep / 交叉读不同仓）。
2. **判定档位无置信度**：三档（复用/配置/要改底层）是定性的。低置信的"复用"比高置信的"要改底层"更该被人看——缺置信度信号决定"哪些自主结论仍需人复核"。
3. **不收敛不沉淀**：见缺口3，与"为什么没收敛"同一件事。

PM 最看重的是**过程记录**（缺口2、3 + 薄弱点3 是一类）。建议以"决策思维链外化"为主线，把三个缺口补成 design.reasoning.md 的 schema + 闸门的 why 留痕。

## 四、关键文件（改之前必读）

| 文件 | 是什么 | 本方向要动它什么 |
|------|--------|-----------------|
| `domains/finance/skills/solution-design/SKILL.md` | 方案设计 skill（五段证据链+对抗loop+3轮不收敛出口） | 补"方案选择why"字段、"必须确认原因"、"不收敛诊断" |
| `common/templates/prd-design-template.md` | design 正文 + reasoning 模板 | 定 design.reasoning.md 的 schema（现在几乎空） |
| `domains/finance/knowledge/gap-judgment.md` | 判定闸门判据（三档+深查铁律+判定对抗） | 判定结论加置信度、判定对抗加异源验证 |
| `common/templates/prd-draft-template.md` | draft reasoning schema（四字段样板） | 参照它的 decision/why/alt-rejected/confidence 扩到 design |
| `common/skills/draft-pipeline/SKILL.md:55-56` | 现有 reasoning 外化的运作范例 | 复用其机制（独立文件+hook豁免+Reviewer阶段2对照） |
| `domains/finance/skills/{rule-learning,rule-graduation}/SKILL.md` | 规则沉淀+晋升 | "为什么没收敛"回流成规则的落点 |

**思想来源**：`three-phase-prd-flow.md`（memory，CoT外化+隔离的由来）；`sepknowledge-flow-gate-gaps-2026-07.md`（memory，三道闸+"规则要进闸门否则每篇重犯"的教训——本方向补的 schema 也要进 contract 的 qualityGate，否则拦不住）。

## 五、动手前想清楚的设计问题（新会话先和 PM 对齐）

1. design.reasoning.md 的 schema 具体要哪些字段？（建议至少：方案候选集 / 选中项+为什么 / 排除项+为什么 / 必须产品确认的点+触发原因 / 盲区）
2. "必须产品确认"的触发原因怎么分类？（资损风险 / 跨域越界不确定 / 现状查不清盲区 / 方案有多个等价解需业务取舍……）
3. 不收敛诊断落哪、要不要自动回流 rule-learning？
4. 置信度用什么刻度（高/中/低够不够）、低置信如何触发人复核？
5. 这些新增的"过程记录"要不要进 node-contract 的 qualityGate（否则按教训会每篇重犯）？

## 六、避坑
- **别只加字段不进闸门**：flow-gate 教训——规则不进 contract qualityGate = 每篇 PRD 重犯。改 skill 正文 + node-contract 双层落地。
- **复用现有 reasoning 机制**，别造第二套外化格式（draft 已有 decision/why/alt-rejected/confidence，design 对齐即可）。
- 改完按项目规则：跑 `tests/run-all.sh` 回归 + /neat-freak 同步。
- 这是"要改底层"级的框架改动——按 gap-judgment 精神，动手前自己先判"现有 reasoning 机制能不能复用满足"，别过度设计。

## 七、相关未提交产物（供参考，非本方向必须）
- `docs/diagrams/prd-flow-by-skill.{mmd,png}`（PM 手工优化过的泳道图，最新）+ `ai-autonomy-flow.{mmd,png}` + `HANDOFF-图生成任务.md`——图生成任务的接力包，与本方向independent。
