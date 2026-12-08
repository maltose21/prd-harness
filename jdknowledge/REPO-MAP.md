# jdknowledge 仓库统一地图

> 本文件是本仓库当前 PRD 生成体系的唯一真相地图。路径核验声明：初版 2026-09-06 亲手核验；2026-09-29 起新增资产经 hooks/check-skill-refs.sh 与 verify-all.sh 机器校验；源码事实只认 `/Users/cuizhaoming1/jd-repos/`，根目录 `repos/` 不是权威源码。

## 1. 当前结论

- 本仓库现在有两套能生成 PRD 的体系并行存在，不能再只按单一框架理解。
- A 套是 `product-prd-framework/` 9 层 PRD 框架，加 `commands/` 12 个命令入口。
- B 套是 `engine/` LangGraph 运行时，入口为 `engine/run.py`，图定义为 `engine/graph_real.py`，节点实现为 `engine/nodes.py`。
- 两套体系共享同一份知识库：`capability-map/`、`applications/`、`docs/training/`、`product-prd-framework/03_domain_packs/`。
- 两套体系共享同一批 jdbean skill：仓内真身在 `engine/skills/`，Claude 入口在 `/Users/cuizhaoming1/.claude/skills/`。
- 当前知识库已推进到 P5；`applications/` 下 26 个 system_facts 目录中，24 个仓已有源码重提内容，`applications/asset/system_facts/` 与 `applications/asset-shop/system_facts/` 仍是 `BLOCKED_source_missing`。
- TRD 灌料已完成 6 批收尾登记：256 篇历史 TRD 的事实已追加到各仓 `system_facts`，来源标记统一为 `TRD-批次N`；`engine/skills/jdbean-knowledge-loader/SKILL.md` 已切到该总账与 `system_facts` 口径。
- PRD 主模板已落地 `Claim Ledger(可溯源结论表)`：关键结论必须记录 `claim_id/source/confidence/human_confirm_required`，待确认项只承接需人工确认的 claim。

## 2. A 套：框架 + 命令

| 项 | 真实路径 | 当前职责 |
|---|---|---|
| PM 入口 | `product-prd-framework/PM_AGENT.md` | 说明 PM 使用入口、标准流程、最小上下文包、输出标注与禁止事项 |
| 框架根 | `product-prd-framework/` | 承载 9 层 PRD 知识框架 |
| PRD 主模板 | `product-prd-framework/06_prd_templates/main_prd_template.md` | 定义产品 PRD 结构和 `Claim Ledger` 可溯源结论表契约 |
| 命令根 | `commands/` | 承载 12 个命令入口 |
| 领域知识包根 | `product-prd-framework/03_domain_packs/` | 承载 7 个业务域知识包和模板目录 |
| 能力地图 | `capability-map/capability-index.yaml` | P4_ready 的业务动作、能力、主辅模块、调用边与待确认边索引 |

A 套 9 层框架：

1. `product-prd-framework/01_input_intake/`
2. `product-prd-framework/02_requirement_taxonomy/`
3. `product-prd-framework/03_domain_packs/`
4. `product-prd-framework/04_decision_trees/`
5. `product-prd-framework/05_golden_cases/`
6. `product-prd-framework/06_prd_templates/`
7. `product-prd-framework/07_reviewers/`
8. `product-prd-framework/08_regression_tests/`
9. `product-prd-framework/09_feedback_loop/`

A 套 12 个命令入口：

- `commands/ask.md`
- `commands/deliver.md`
- `commands/design.md`
- `commands/distill.md`
- `commands/draft.md`
- `commands/extract-thinking.md`
- `commands/extract.md`
- `commands/ground-check.md`
- `commands/harvest.md`
- `commands/intake.md`
- `commands/learn.md`
- `commands/sync-core.md`

A 套 7 个业务域知识包：

- `product-prd-framework/03_domain_packs/finance/`
- `product-prd-framework/03_domain_packs/budget/`
- `product-prd-framework/03_domain_packs/jobs/`
- `product-prd-framework/03_domain_packs/board/`
- `product-prd-framework/03_domain_packs/sep/`
- `product-prd-framework/03_domain_packs/shoppingbeans/`
- `product-prd-framework/03_domain_packs/mall/`

补充：`product-prd-framework/03_domain_packs/_template/` 是模板目录，不计入 7 个业务域。

## 3. B 套：LangGraph 引擎

| 项 | 真实路径 | 当前职责 |
|---|---|---|
| 引擎根 | `engine/` | LangGraph PRD 运行时和测试文件所在目录 |
| CLI 入口 | `engine/run.py` | 按指定 PRD ID 运行流程，支持断点续跑 |
| 图入口 | `engine/graph_real.py` | 定义 7 阶段 StateGraph，以及通过、修复、阻塞三类 gate 出口 |
| 节点实现 | `engine/nodes.py` | 定义 writer、gate、阶段策略、命令指南映射和 jdbean skill 映射 |
| 状态模型 | `engine/state.py` | 定义 PRDState、Artifact、Gate、Finding、OpenQuestion 等状态对象 |
| 状态查看 | `engine/status.py` | 查看指定 PRD 的 checkpoint 与阶段状态 |
| 依赖说明 | `engine/requirements.txt` | 记录 LangGraph 运行依赖 |
| 回归测试 | `engine/test_flow.py` | 覆盖引擎流程回归场景 |
| skill 真身 | `engine/skills/` | 24 个 jdbean skill 的仓内目录 |

B 套 7 个阶段来自 `engine/graph_real.py` 与 `engine/nodes.py`：

1. input_intake：输入澄清
2. routing：能力路由
3. outline：大纲规划
4. draft：正文起草
5. review：独立评审
6. compress：终版交付
7. feedback：反馈回写

B 套 writer 与 A 套命令指南存在显式映射：`engine/nodes.py` 中 `WRITER_SKILLS` 指向 jdbean skill，`COMMAND_GUIDES` 指向 `commands/` 下的命令文档。

### 共享资产层（两套共用，不属于 B 套引擎）

| 资产 | 路径 | 职责 |
|---|---|---|
| 校验层 | `hooks/`（8 脚本） | build-card-index（索引+锚点/日期双向漂移）、query-cards（双语言检索）、validate-prd-source-coverage（Claim Ledger 硬拦）、check-freshness（TTL 含 route）、check-skill-refs、check-anchor-drift、check-card-health、verify-all（21 项回归） |
| L0 卡片索引 | `knowledge/_index/cards.json` | 规则+枚举+节锚点（数字以 count 为准），派生索引可重建，非知识本体 |
| 评测总纲 | `08_regression_tests/eval-method-map.md` | 十法映射；对抗样本集在 `known_bad_cases/adversarial-cases.md` |

## 3.5 三层渐进式披露（对齐 AI Native 落地实践）

知识加载按"L0 索引 → L1 命中 → L2 展开"渐进，不全量灌入：

1. **L0**：读 `knowledge/_index/cards.json`（或 `bash hooks/query-cards.sh`）按关键词/代码符号/稳定ID 拿到 `(path, line, end_line)`。
2. **L1**：按范围精确 Read 规则行/节，不整文件加载。
3. **L2**：按需沿 `code_anchor` 到 `~/jd-repos/<repo>` 源码核实，或沿 TRD 批次标记展开。

双语言通道：业务关键词走 `title/summary/tags`（语义），代码符号走 `--anchor` 反查 `code_anchor`（精准）。

## 4. 共享知识库与事实来源

| 层 | 真实路径 | 谁使用 | 使用规则 |
|---|---|---|---|
| 能力地图 | `capability-map/` | A 套、B 套 | 路由、主辅模块、调用边、确认状态的共同依据 |
| 仓域登记 | `capability-map/repo-domain-registry.yaml` | A 套、B 套 | 26 个应用仓与 7 个业务域的登记来源 |
| 能力索引 | `capability-map/capability-index.yaml` | A 套、B 套 | P4_ready 可检索能力地图 |
| 源码事实 | `applications/` | A 套、B 套 | 承载各仓 system_facts，PRD 结论必须从这里向上转写 |
| TRD 灌料事实 | `applications/<仓>/system_facts/` | A 套、B 套、loader | 来源标记为 `TRD-批次N`，按已验证业务事实加载并保留来源 |
| 已完成事实样例 | `applications/jifen-soa/system_facts/` | A 套、B 套 | 已有源码事实的应用仓样例 |
| 阻塞事实样例 | `applications/asset/system_facts/` | A 套、B 套 | 源码未到，必须标 BLOCKED |
| 阻塞事实样例 | `applications/asset-shop/system_facts/` | A 套、B 套 | 源码未到，必须标 BLOCKED |
| 训练输入 | `docs/training/` | A 套、B 套 | 只能作为真实 PRD 输入料和 eval 参考，不能替代源码事实 |
| 方法论资产 | `docs/prd-sources/` | A 套、B 套 | 流程方法论（思维框架/因子库/需求类型骨架/失效模式种子/维度规范/宪法原则出处），2026-09-29 自 legacy 迁入，skill 引用的权威落点 |
| PRD 产物 | `docs/prd/` | B 套直接写入，A 套也按该结构交付 | 承载输入、阶段产物、评审和终版；分阶段存档规范见 `product-prd-framework/06_prd_templates/prd_artifact_layout.md`（初版落 `draft/v1.md`、终版落 `deliver/final.md`，禁止只留扁平单文件） |
| 历史归档 | `legacy/` | 只读历史 | 不作为新库业务事实来源 |
| 仓外源码 | `/Users/cuizhaoming1/jd-repos/` | A 套、B 套 | 唯一权威源码根目录 |
| 非权威源码 | `repos/` | 不应使用 | 根目录下的编译产物/旧材料，不作为事实来源 |

## 5. Skill 读取关系

- 仓内唯一真身：`engine/skills/`，当前有 24 个 jdbean skill 目录。
- 知识加载入口：`engine/skills/jdbean-knowledge-loader/SKILL.md`，当前读取总账、能力地图、域知识包和 `applications/<仓>/system_facts/`，不再读取旧 `knowledge/product-cognition` 路径。
- Claude Code 可见入口：`/Users/cuizhaoming1/.claude/skills/`，当前有 24 个 jdbean 软链指向 `engine/skills/` 下同名目录。
- 已抽样确认软链：`/Users/cuizhaoming1/.claude/skills/jdbean-chat-intake` 指向 `engine/skills/jdbean-chat-intake`。
- 已抽样确认软链：`/Users/cuizhaoming1/.claude/skills/jdbean-terminology-verifier` 指向 `engine/skills/jdbean-terminology-verifier`。
- B 套运行时通过 `engine/nodes.py` 的 `WRITER_SKILLS` 选择 jdbean skill；A 套命令通过 `commands/` 说明人工/Claude 应加载哪些知识。

## 6. 两套重叠点

| 重叠点 | 说明 | 影响 |
|---|---|---|
| PRD 阶段 | A 套命令与 B 套阶段都覆盖输入、路由、设计/大纲、起草、评审、交付、反馈 | 同一能力有两份流程说明，容易发生阶段命名和完成标准漂移 |
| 知识读取 | 两套都依赖 `capability-map/`、`applications/`、`docs/training/` 和领域包 | 知识更新必须同时验证命令入口和 engine gate |
| skill 使用 | 两套都使用 jdbean skill，且 skill 真身在 `engine/skills/` | skill 变更会同时影响命令体验和 LangGraph 运行时 |
| 交付产物 | 两套都围绕 PRD 输入、草稿、评审、终版和反馈沉淀 | 产物目录和命名已由 `06_prd_templates/prd_artifact_layout.md` 统一约束（初版/终版分开存），供自动评分比对初版→终版演进 |

## 7. 两套冲突点

| 冲突点 | 当前事实 | 风险 |
|---|---|---|
| 权威入口 | A 套入口是 `product-prd-framework/PM_AGENT.md` 与 `commands/`；B 套入口是 `engine/run.py` | PM、工程和自动化各走一套入口，排障与培训成本高 |
| 流程粒度 | A 套按命令和 9 层知识框架组织；B 套按 7 阶段图和 gate 组织 | 阶段边界不完全同构，后续若强行合并可能丢失细节 |
| 质量门 | A 套偏协议/Reviewer；B 套偏 deterministic gate、语义 gate 与 checkpoint | 同一 PRD 在两套中可能出现不同的通过/打回标准 |
| skill 文档 | `engine/skills/jdbean-knowledge-loader/SKILL.md` 已校准到 `system_facts`、域知识包和能力地图 | 后续若再新增事实批次，必须同步更新总账与 loader 的批次口径 |
| 决策权 | 废弃 A 或 B 都是不可逆架构选择 | 本刀只给路线和推荐，不直接动手整合 |

## 8. 整合路线

| 路线 | 做法 | 代价 | 风险 | 适用场景 |
|---|---|---|---|---|
| A 主废 B | 保留 `product-prd-framework/` 与 `commands/` 为唯一生成体系，停止推进 `engine/` 运行时 | 低到中：文档口径容易统一，但要补一套人工流程的可观测与回归机制 | 丢失 LangGraph checkpoint、gate、自动续跑和阶段级可观测能力 | 领导决定短期只要稳定人工/Claude 命令，不投入自动化编排 |
| B 主废 A | 以 `engine/` 为唯一入口，把 A 套知识沉淀为 engine 可调用资源 | 高：需要迁移命令语义、PM 使用说明、Reviewer 规则和回归入口 | 自动化优先会牺牲 PM 可读性；若 skill/知识路径未校准，风险集中放大 | 领导决定本仓目标是工程化流水线和可重复执行 |
| 两套融合 | 保留 A 套为知识与 PM 协议层，保留 B 套为编排与 gate 层，统一入口地图、阶段命名、产物契约和验收标准 | 中到高：需要逐层对齐命令、engine 阶段、skill、产物目录和回归 | 短期复杂度最高；若没有统一 owner，容易继续双轨漂移 | 推荐路线：既保留 P5 知识资产，又利用 LangGraph 的自动化与可观测能力 |

推荐：走“两套融合”。理由是 A 套已沉淀 P5 业务知识、命令协议和 Reviewer，B 套已具备 7 阶段可运行编排、gate 和 checkpoint；直接废任一套都会损失已完成资产。融合路线的第一步不应改代码，而应先统一入口、阶段对照、产物契约、skill 知识路径和验收标准。
