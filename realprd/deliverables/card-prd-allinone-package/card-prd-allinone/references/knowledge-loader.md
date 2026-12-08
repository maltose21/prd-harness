---
name: card-knowledge-loader
description: 卡中台知识库加载引擎——按查询/需求关键词识别涉及哪些模块，加载对应的双层知识文件（Core 代码真相 + Product 产品验证），返回按层标记的结构化上下文。这是 /ask、/extract、/design、/draft 的知识加载前置。纯加载不分析、不判归属、不写知识库。
when_to_use: |
  - /ask 命令：回答卡中台业务问题前，先加载相关知识
  - /extract、/design、/draft 启动：主流程分析前加载全局 + 相关模块知识
  - 用户粘贴需求文本待分析，或说"本次涉及充值模块"
  - 给定需求描述需自动识别涉及哪些模块并加载
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep"]
---

# Knowledge Loader — 卡中台知识加载引擎

本 skill 读取卡中台产品知识库，返回结构化上下文，供回答业务问题或 PRD 分析使用。

## Knowledge Architecture — 双层知识库

知识库分为两层，加载时必须同时加载两层：

- **Core 层**（`knowledge/core/`）：从代码/研发文档提取的事实，作为 PRD 生成的首要来源
- **Product 层**（`knowledge/modules/`）：PM 确认/口述/已上线终版 PRD 沉淀的业务规则，作为交叉验证和补充

PRD 生成时 Core 优先；两层描述冲突时标注差异供 PM 确认。

## When to invoke

- **Scenario A — /ask command.** Load relevant knowledge to answer a business question about 卡中台.
- **Scenario B — /extract、/design、/draft starts.** The main PRD pipeline needs product context before analysis begins. Load global knowledge + relevant module files.
- **Scenario C — User mentions specific modules.** User says "本次涉及充值模块" or similar — load the specified modules.
- **Scenario D — Auto-detection from requirement text.** Given a requirement description or question, identify which modules are involved and load them.

## Core Responsibilities

1. Always load `knowledge/core/global.md` first (mandatory — code truth)
2. Always load `knowledge/modules/global.md` (mandatory — product context)
3. Always load `knowledge/domain/learned-rules.md` — 已学习规则必须每次加载，命中时直接应用
4. Identify which modules are relevant based on query/requirement text keywords
5. Load both `knowledge/core/{module}.md` and `knowledge/modules/{module}.md` for each matched module
6. Load `knowledge/domain/glossary.md` if terminology questions are involved
7. Load `knowledge/domain/card-platform-constitution.md` if PRD Phase 2 or constraint/rule questions are involved
8. Load `knowledge/process/reality-grounding.md` when starting /extract or any Phase 1 requirement analysis; this is the mandatory Step 4.5 gate before question routing
9. Load `knowledge/judgment-cards/README.md` and matched judgment cards when deciding whether the current system already has a capability; cards are the first stop before Core/source deep dives
10. （本包未内置 code-context 源码层）遇代码相关问题时，标注需研发确认，不下钻源码
11. Load `knowledge/core/_aggregate/call-chains.md` if the query involves 跨模块调用链路/上下游依赖/外部系统/MQ 流向；load `knowledge/core/_aggregate/config-and-rules.md` if it involves 配置能力/计算规则/业务玩法（推档位/选优/状态机门禁/活动类型矩阵）。二者是横切派生视图，作快速入口，细节仍以模块 core 为准
12. Load `knowledge/domain/cross-module-rules.md` when matched modules ≥ 2, or the query involves 跨模块联动/上下游协同/退款逆向/状态同步/多系统一致性；跨模块规则是 Product/Domain 层约束，不能用 call-chains 聚合替代
13. When starting `/extract`, `/design`, or `/draft`, also expose the process single-truth files needed by later pipeline steps: `knowledge/process/requirements-dimensions.md`（BRD充分性评估）、`knowledge/process/requirement-analysis-spines.md`（Phase 1 失效模式库）、`knowledge/process/requirement-type-spines.md`（需求类型路由）、`knowledge/domain/thinking-factors.md`（因子项）
14. When starting `/design`, additionally expose `knowledge/templates/feature-list-template.md`（feature list 模板与拆分原则单一真相源）
15. When starting `/draft`, additionally expose Writer/Reviewer contract files: `knowledge/process/writer-step-checklist.md`（Writer Step 自检）、`knowledge/process/thinking-model-checklist.md`（Reviewer D7 checklist）、`knowledge/process/thinking-model-grading.md`（D7 严重度）、`knowledge/process/prd-quality-standard.md`（L0/L1/L2 分层）
16. Return the combined knowledge as structured output, clearly separating Core and Product layers

## Module Detection Keywords

> ⚠️ 本表派生自单一真相源 `knowledge/modules/global.md`「模块详情加载说明」表。修改模块清单/关键词请改源再同步此表，勿在此独立增删模块，避免漂移。

| Module | Core File | Product File | Keywords |
|--------|-----------|-------------|----------|
| 结算域 | knowledge/core/settlement.md | knowledge/modules/settlement.md | 结算、勾选、使用卡、回滚、混合结算 |
| "我的"域 | knowledge/core/my-cards.md | knowledge/modules/my-cards.md | 我的卡、卡列表、卡详情、余额汇总、膨胀金 |
| 充值域 | knowledge/core/recharge.md | knowledge/modules/recharge.md | 充值、预占、下单、支付、送礼 |
| 推荐域 | knowledge/core/recommendation.md | knowledge/modules/recommendation.md | 推荐、即买即用、充值档位、商详、购物车 |
| 转赠域 | knowledge/core/transfer-gift.md | knowledge/modules/transfer-gift.md | 转赠、送礼、收礼、退回 |
| 认款域 | knowledge/core/claim-fund.md | knowledge/modules/claim-fund.md | 认款、审批、XBP、台账 |
| 店铺展示域 | knowledge/core/shop-display.md | knowledge/modules/shop-display.md | 店铺、直播、会员中心、品牌卡余额、入会、选优 |
| 饭卡域 | knowledge/core/meal-card.md | knowledge/modules/meal-card.md | 饭卡、品牌饭卡、代我充、超级月卡、月卡、直充、JD饭卡 |

## Process

1. Read `knowledge/core/global.md` (code truth — mandatory)
2. Read `knowledge/modules/global.md` (product context — mandatory)
3. Read `knowledge/domain/learned-rules.md` — 已学习规则必须每次加载，命中时直接应用
4. If user specified modules, load both `core/{module}.md` and `modules/{module}.md` for each
5. If auto-detecting, scan the requirement/query text for keywords from the table above
6. Load matched module files (both core and product layers)
7. If question involves terminology → also load `knowledge/domain/glossary.md`
8. If PRD Phase 2 or question involves rules/constraints → also load `knowledge/domain/card-platform-constitution.md`
9. If starting /extract or Phase 1 requirement analysis → load `knowledge/process/reality-grounding.md`
10. If the task asks/needs to judge "现状有没有某能力", "要不要改", "复用/配置/真新增", or invokes card-reality-gap-checker → load `knowledge/judgment-cards/README.md` first, then grep `knowledge/judgment-cards/` for matching card names/keywords; if no card matches, state `判断卡：⬜ 未覆盖，需下钻 Core/源码`
11. If question involves code-level details → 本包无源码层，降级标注 ⚠️ [需确认:研发]，不下钻
12. If question involves 跨模块链路/依赖 → load `knowledge/core/_aggregate/call-chains.md`；if involves 配置/计算规则/玩法 → load `knowledge/core/_aggregate/config-and-rules.md`
13. If matched modules ≥ 2 or query involves 跨模块联动/上下游协同/退款逆向/状态同步/多系统一致性 → load `knowledge/domain/cross-module-rules.md`
14. If starting `/extract`, `/design`, or `/draft` → load `knowledge/process/requirements-dimensions.md`、`knowledge/process/requirement-analysis-spines.md`、`knowledge/process/requirement-type-spines.md`、`knowledge/domain/thinking-factors.md`
15. If starting `/design` → also load `knowledge/templates/feature-list-template.md`
16. If starting `/draft` → also load `knowledge/process/writer-step-checklist.md`、`knowledge/process/thinking-model-checklist.md`、`knowledge/process/thinking-model-grading.md`、`knowledge/process/prd-quality-standard.md`
17. Return: loaded file names + full content of each loaded file, separated by layer

## Output Format

Return a structured summary:
```
## 已加载知识
- 已学习规则：✅（必加载）
- Core 全局层：✅
- Product 全局层：✅
- 术语表：✅/⬜
- 宪法：✅/⬜
- 现状接地：✅/⬜（reality-grounding）
- 判断卡：✅/⬜（匹配卡列表；未覆盖则说明需下钻 Core/源码）
- 代码上下文：✅/⬜
- 横切聚合：✅/⬜（链路依赖 call-chains / 配置计算 config-and-rules）
- 跨模块规则：✅/⬜（cross-module-rules，多模块或联动需求必加载）
- 流程规则：✅/⬜（requirements-dimensions / requirement-analysis-spines / requirement-type-spines / thinking-factors；/design 另加载 feature-list-template；/draft 另加载 writer-step-checklist / thinking-model-checklist / thinking-model-grading / prd-quality-standard）
- 模块：{module1}, {module2}, ...（Core + Product 双层）

## Core 层（代码真相）

### 全局
{content of core/global.md}

### {module1}
{content of core/{module1}.md}

## Product 层（产品验证）

### 全局
{content of modules/global.md}

### {module1}
{content of modules/{module1}.md}

## 已学习规则
{content of learned-rules.md}

## 术语表（如加载）
{content}

## 宪法（如加载）
{content}

## 现状接地（如加载）
{content of reality-grounding.md}

## 判断卡（如加载）
### README
{content of judgment-cards/README.md}

### {matched-card}
{content}

## 跨模块规则（如加载）
{content of cross-module-rules.md}

## 流程规则（如加载）
{content of requirements-dimensions.md / requirement-analysis-spines.md / requirement-type-spines.md / thinking-factors.md / writer-step-checklist.md / thinking-model-checklist.md / thinking-model-grading.md / prd-quality-standard.md}
```
