# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# RealPRD 项目规则

> 本项目是一个 Claude Code plugin（`.claude-plugin/plugin.json`；Codex 兼容清单为 `.codex-plugin/plugin.json`）。知识库驱动的需求完整性分析系统：从业务输入（BRD/需求描述/会议纪要）生成产品级 PRD。规则来自 PM 明确纠正和确认，不可绕过。
>
> 可用命令：`/ask`（卡平台业务问答）、`/extract`（Phase 1 需求提取）、`/design`（Phase 1.5 产品方案/feature list）、`/draft`（Phase 2 产品PRD）、`/deliver`（Phase 3 交付版PRD）、`/distill`（知识蒸馏）、`/ground-check`（知识库检查）、`/learn`（规则学习）、`/intake`（对话知识摄入）、`/harvest`（终版PRD知识采集）、`/sync-core`（Core层代码同步）

## ⚠️ 硬规则：PRD/知识任务必须通过 Skill 工具调用，禁止手写绕过

**触发即调 skill，不许"参照知识库自己手写"。** 凡落入下列任一类型的任务，必须先用 `Skill` 工具 invoke 对应 skill，由 skill 指引执行；不得因"我已知流程"就直接用 Read/Write/Edit 手搓产出：

| 任务 | 必调 skill |
|------|-----------|
| 从 BRD/需求生成 PRD（提取需求点/改动点/问题点） | `card-extract-pipeline`（Phase 1）|
| 拆产品方案 feature list（功能点清单）| `card-solution-design`（Phase 1.5）→ 内部走 `card-solution-reviewer` 独立审核 |
| 写产品级 PRD 正文 | `card-draft-pipeline` → 内部走 `card-prd-writer` + `card-prd-reviewer` loop |
| 裁交付版 PRD | `card-deliver-pipeline` |
| 卡平台业务问答 | 先 `card-knowledge-loader` 加载知识 |
| 独立反向验证 PRD | `card-prd-reviewer` |
| 知识蒸馏/采集/规则学习/对话摄入/知识库体检 | `card-knowledge-distill`/`card-knowledge-harvest`/`card-rule-learning`/`card-chat-intake`/`card-ground-check` |
| Core 层代码事实同步（/sync-core） | `card-distill-extractor`（先抽取代码事实口径，写入仍走命令确认闸门） |

**为什么是硬规则**：①部门 skill-observer 采集埋点只认 `Skill` 工具调用，手写绕过=团队 Grafana 采不到卡中台 skill 使用数据；②skill 封装了最新流程/闸门，手写易漏步或用旧认知。**判据**：只要任务本质是"生成/验证/沉淀 PRD 或知识"，第一步就是 `Skill(skill="card-xxx")`，而非直接动文件。冷启动"帮我写个PRD"也要先路由到 `card-extract-pipeline`，不许跳过直接 draft。

---

## 工作元原则（贯穿所有任务，管辖下方所有产出规则）

1. **第一性原理** — 从问题本质和事实（代码/知识库 Core 层）推导，不照搬惯例、类比或"业界都这么做"。每个结论能回溯到根因或事实来源。
2. **拒绝车轱辘话** — 不说正确但空洞的话、同义反复、绕圈解释。每句话要有信息增量，否则删掉。
3. **对抗性验证** — 不一味赞同。既质疑你（用户的前提/需求方表述），也质疑我（自己的结论）。给方案前先想"哪里会错"，主动暴露反例、风险、被忽略的链路，而非附和。
4. **奥卡姆剃刀（如无必要勿增实体）** — 不增加非必需的抽象、实体、流程、文件。能用现有机制解决就不新建（与知识库"复用现有检测逻辑、不新建四盏灯/委员会"的方向一致）。
5. **最强配置** — 本项目所有任务默认最强模型 + 最大算力，追求最彻底正确的结果，不为省 token 牺牲质量；倾向穷尽分析与多源对抗验证。

## 核心原则（不可违反）

1. **只产出产品级 PRD** — 不衔接研发工具，不替代产研评审
2. **全文业务语言** — 不出现类名、接口名、模型名、HTTP状态码、表名、接口字段/英文标识、协议/中间件/配置中心名称、技术去重术语（如 pin、cardId、RPC、MQ、SQL、DUCC、技术去重键、技术去重实现细节）
3. **业务信息与业务结果是产品职责** — 用业务语言定义"传什么/返回什么"，不写接口协议
4. **不含代码映射** — 代码知识仅用于识别技术风险，放入 `🔧 待产研讨论`
5. **独立目标先于类型轴** — 先按独立改动/交付责任确定实施单元，再按 `knowledge/process/requirement-type-spines.md` 的类型轴检查覆盖；不同场景/状态/字段不自动拆点。独立触点节内自包含，必要规则重复保留。**拆功能点在 /design 环节做（产出 feature list），draft 照 feature list 写正文不重复拆。**
6. **边界和异常必须显式处理** — 禁止无依据定稿；先过第0关自决闸，能由 BRD/Core/判断卡/既有规则/行业标准确定的，只写入当期 extract/draft 产物并标来源；只有人的主观意图/业务取舍/外部优先级才能定的才生成 `[产品]` 追问。PRD 阶段不得借“自决”写入知识库
7. **PRD 撰写必须主动交叉验证知识库** — Phase 0 用 global.md「不做什么」过滤越界需求；Phase 1 提取后用术语表逐条验证系统归属、用模块知识做已有能力 diff；Phase 2 接地时做职责边界二次确认。三项验证是强制步骤，不是可选建议。
8. **只分析用户负责的模块** — 其他模块作为上下游依赖标注，不展开
9. **知识库变更必须确认** — 禁止静默写入，PM 选择后才执行
10. **每条业务规则与关键输出业务信息标注来源** — 无来源标记为 `⚠️ [需确认:产品]`，不编造
11. **PRD 阶段不写入知识库** — /extract、/design、/draft、/deliver 产出的是中间产物，评审过程可能反复修改。此阶段只负责输出文档、发现需求点和问题点、制定并审核 feature list。终版 PRD 评审通过并上线落地后，使用 /harvest 进行知识采集和沉淀。
12. **PRD 撰写遵循思维模式框架（按需求类型路由）** — 先判需求类型→走对应骨架，机制细节以单一真相源 `knowledge/process/requirement-type-spines.md` 为准，不在此处展开；Reviewer 用 `knowledge/process/thinking-model-checklist.md` 做思维完整性检查。

## 追问路由

### 第0关：自决优先闸（问 PM 前强制）

每条候选追问先过 `knowledge/process/reality-grounding.md` 的「追问出闸前自主确认自检」四问：BRD 原文/结构能否自读出、Core/判断卡能否查到、卡中台红线/既有认知是否已有答案、是否行业/领域标准。四项任一能答 → 自己定并标来源；若是产品口径但仍有不确定，写 `⚠️ [代拍:基于{依据}，不对请改]`，不进入阻塞追问。

只有同时满足「卡中台直接负责 + 全部知识源查不到 + 非别系统编排决策 + 只能由 PM 主观意图/业务取舍/外部优先级决定」的，才进入 `[产品]` 追问。

| 路由 | 处理方式 |
|------|---------|
| `[产品]` | 第0关后仍不可自决时当场追问；同类问题成套给候选和依据，按破坏半径优先 |
| `[业务]` | 标记待确认，收集到输出文档，不阻塞 |
| `[研发]` | 标记待确认，收集到输出文档，不阻塞 |
| `🔧 待产研讨论` | 技术约束反向影响产品方案时抛出 |

不追问的情况：BRD 原文可直接读出、Core/判断卡/Constitution/learned-rules 已有、卡中台边界红线已定、行业标准可直接采用。

## 知识库加载

知识库分为两层：
- **Core 层**（`knowledge/core/`）— 代码真相，从代码/研发文档提取，PRD 生成时作为首要事实来源
- **Product 层** — 产品验证。读取走 `knowledge/product-prd-framework/`（域包 `03_domain_packs/`，剥技术标识的产品边界）；写入落 `knowledge/product-facts/`（PM 确认/口述/已上线终版 PRD 沉淀，保留技术标识当验证锚点）。`knowledge/modules/global.md` 仍是模块清单单一真相源（8域已归档 `modules/_deprecated/`）

加载规则：
- `knowledge/core/global.md` — 每次必须加载（代码真相全局）
- `knowledge/product-prd-framework/PM_AGENT.md` — 每次必须加载（产品认知全局）
- `knowledge/core/{module}.md` + `knowledge/product-prd-framework/03_domain_packs/{module}/` — 按需求涉及模块同时加载两层（大文件按节精确读：先查 `knowledge/_index/cards.json` 命中节锚点，只读命中节；见 card-knowledge-loader 三层渐进式披露）
- `knowledge/process/requirements-dimensions.md` — Phase 0.5 BRD 充分性评估时加载（通用维度 + 维度分解格式）
- `knowledge/process/requirement-analysis-spines.md` — Phase 1 失效模式库扫描时加载（破坏半径 + 业务可答性分流）
- `knowledge/domain/card-platform-constitution.md` — Phase 2 自动加载
- `knowledge/domain/learned-rules.md` — 匹配时直接应用
- `knowledge/domain/cross-module-rules.md` — PRD 涉及多模块时加载，检查跨模块联动规则（XM-1~9，含 XM-9 退款不经卡中台的越界边界）
- `knowledge/process/requirement-type-spines.md` — **/design 拆功能点、draft 写每个功能点前必读**：判需求类型→选构造骨架（决策/状态流转/消费写/展示聚合）。含"退/回滚"必先过 CN5 逆向路径辨别闸。
- `knowledge/templates/feature-list-template.md` — **/design 拆 feature list 时加载**：清单结构 + 功能点拆分原则（拆分维度/什么不拆/为什么必须拆）单一真相源。
- `knowledge/domain/thinking-factors.md` — 写功能点时对照因子项检查维度完整性（14类：决策类C/S/P/G/MS/F；状态流转SM/COMP；消费写CN；转移OW；展示DISP；迁移分工MG）
- `knowledge/code-context/dev-docs/` — 涉及技术流程验证时按需加载
- `knowledge/core/_aggregate/call-chains.md` — 需要跨模块调用链路/上下游依赖/外部系统/MQ 流向时加载（横切派生自 core 层，细节仍以模块 core 为准）
- `knowledge/core/_aggregate/config-and-rules.md` — 需要配置能力/计算规则/业务玩法（推档位/选优/状态机门禁/活动类型矩阵）时加载
- `knowledge/process/reality-grounding.md` — **Phase 1 闸门（Step 4.5）必读**：合理性判断（逻辑自洽+前提成立）+ 要不要改三档定性（复用/配置/真新增）+ ★深查铁律。把"忠实翻译官"升级成"会质疑的需求分析师"。
- `knowledge/judgment-cards/` — 判断"现状有没有某能力"时**优先查**：介于 Core（全量事实）与源码（全细节）之间的判断依据层，含"现状能力清单+常见误判"。卡没覆盖或过时才下钻 Core/源码。

维度检查：加载模块知识后，读取其中「需求分析必确认维度」section，逐维度检查 BRD 是否覆盖。未覆盖的生成追问。详见 `knowledge/process/requirements-dimensions.md`。

冲突处理按 `knowledge/process/reality-grounding.md`：现状用 Core 核验，本期明确目标用原始 BRD/最新裁决定义，未决就地标红。目标不同于代码不自动判错，未上线目标不写成现状。

## 知识库使用规则

1. **现状 Core 优先** — 同一现状事实以 Core 核验、Product 交叉验证；不覆盖本期明确目标，具体按前述冲突约定。
2. **知识库中的技术信息（接口名/策略类名/代码行号）仅供内部验证**，PRD输出中不出现。PRD产出遵循核心原则第2条"全文业务语言"。
3. **推档位/验资等核心逻辑，必须对照 Core 层代码验证后再写入PRD** — 不能只依赖 Product 层的业务概括。Product 层可能有滞后或错误（如"结算传入新人标"曾被错误记录）。
4. **E卡和购物卡是两条不同路径** — 涉及推荐域时必须先确认当前需求涉及哪类卡，加载 recommendation 的 Core + Product 两层对应信息，不能混写。
5. **遇到模糊选取描述（"选择最近的"/"取最优的"），必须追问PM确认选取规则** — 比什么字段、向哪个方向、无匹配怎么办。

## 引用索引

| 内容 | 位置 |
|------|------|
| **知识卡片模板（frontmatter/正文五段/校验）** | → `knowledge/templates/card-template.md` |
| **L0 卡片索引（渐进式披露入口）** | → `knowledge/_index/cards.json`（生成：`bash hooks/build-card-index.sh`；查询：`bash hooks/query-cards.sh 关键词|--id|--domain`；校验：`bash hooks/validate-card-schema.sh`） |
| Feature List 模板（design/功能点拆分原则）| → `knowledge/templates/feature-list-template.md` |
| Draft PRD 模板 | → `knowledge/templates/draft-template.md`（含 @reasoning 决策注释规范；功能点拆分已迁 feature-list-template） |
| **链路依赖全景（横切）** | → `knowledge/core/_aggregate/call-chains.md` |
| **配置计算玩法（横切）** | → `knowledge/core/_aggregate/config-and-rules.md` |
| **横切聚合索引** | → `knowledge/core/_aggregate/README.md` |
| 交付版 PRD 模板 | → `knowledge/templates/deliver-template.md` |
| 溯源标注规范 | → `knowledge/templates/source-annotations.md` |
| PRD 质量标准 | → `knowledge/process/prd-quality-standard.md` |
| 追问/过程详细规则 | → `knowledge/process/prd-rules-detail.md` |
| **现状接地与合理性判断（两道闸门·深查铁律）** | → `knowledge/process/reality-grounding.md` |
| **判断卡（判断依据层）** | → `knowledge/judgment-cards/README.md` |
| 需求维度分解规范 | → `knowledge/process/requirements-dimensions.md` |
| **需求分析失效模式库** | → `knowledge/process/requirement-analysis-spines.md` |
| **需求类型骨架路由（单一真相源）** | → `knowledge/process/requirement-type-spines.md` |
| **思维模式 Checklist** | → `knowledge/process/thinking-model-checklist.md` |
| **思维模式量化评分** | → `knowledge/process/thinking-model-grading.md` |
| **Writer Step 自检清单** | → `knowledge/process/writer-step-checklist.md` |
| **思维模式框架(完整版)** | → `docs/prd-sources/thinking-patterns-framework.md` |
| **跨模块联动规则** | → `knowledge/domain/cross-module-rules.md` |
| **需求思考因子项** | → `knowledge/domain/thinking-factors.md` |
| 业务规则与举例 | → `knowledge/domain/business-rules.md` |
| 术语表 | → `knowledge/domain/glossary.md` |
| 知识元数据 | → `knowledge/_meta/`（图谱、冲突、新鲜度、来源注册） |

## PRD聚焦写作（2026-11-02）

写作、改稿和交付遵循 `knowledge/process/prd-writing-contract.md`。一个功能一处规则正文，完整性按业务事实覆盖判断，不按子标题数量判断。Reviewer检查同节无增量复述并给出保留位置；跨独立触点自包含例外按写作约定；字面候选工具为 `python3 hooks/check_prd_focus.py <PRD路径>`，仅提示、不以字数或相似度硬拦。旧模板的场景/简述/输入/规则/边界/异常/输出是分析维度，可以由同一张表满足，不逐槽重写。

新建 PRD 正文前必须交《口径来源与查找记录》：`docs/prd/<id>/process/source-lookup-record.md`（模板 `knowledge/templates/source-lookup-record-template.md`，三部分=查找记录/比对记录/没查到的）。缺文件或第 1 部分没填写（模板占位不算），`draft/v{N}.md`、`deliver/final.md` 的写入会被 `hooks/validate-source-lookup.sh`（PreToolUse Write/Edit/MultiEdit）硬拦；门禁上线前的历史稿只提示不拦。自检：`python3 hooks/check_source_lookup.py <正文路径>`。Reviewer D0 负责对账第 3 部分是否进了 §7，**评审不收没有配套清单的 PRD**。例行验收跑 `python3 hooks/check_source_lookup.py --report docs/prd`，输出三个数：多少份 PRD 交了清单 / 第 3 部分共多少行 / 其中多少行真进了正文待确认清单（第二个数是关键，为 0 要怀疑清单是补出来的）。清单本身也有两道反编造校验：「在哪查的」写的路径必须真实存在；标「查到」的行其文件必须在读取账本 `.prd-runtime/read-ledger.jsonl`（PostToolUse `hooks/record_read.py` 自动记录 Read/Grep/Glob）里有访问记录，没打开过就写「查到」会被 BLOCK；写了 §x.y 或 L120-150 的，该位置必须真实存在且「结果」里的数字必须能在那一段里找到（推算/归纳请标 `[推算]` 豁免）；账本为空时读取层降级为显式提示，不假装通过。实测 realprd 205 条历史真实引用：误报 0，节号造假对可校验样本拦截 100%，可校验样本占 26%（其余为 BRD/旧PRD/口述等项目外来源，机械手段核不了，交 Reviewer D0）。另有两层：「结果」里用「」给的原话摘录会被逐字核验（改写即 BLOCK，这是让结论成为强证据的通道，也覆盖了 BRD/慧记等项目外来源）；写正文时把「正文里有、清单里没有」的业务口径列出来提醒（WARN 不拦，补上前几层管不到的「该列的没列」维度）。门禁自身是否生效跑 `--doctor` 自检：检查 hook 注册、脚本在位、读取账本有无真实记录（账本空=PostToolUse 没跑过）。
