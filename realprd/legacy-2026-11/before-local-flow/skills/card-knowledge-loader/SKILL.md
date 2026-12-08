---
name: card-knowledge-loader
description: 卡中台知识库加载引擎——L0 按词查询卡片索引（knowledge/_index/cards.json）→ 按命中做 L1 节级/卡片级加载（Core 代码真相 + Product 产品验证）→ 按需 L2 沿 related/code_refs 展开，索引缺失时回退关键词表整文件加载，输出带命中清单留痕。这是 /ask、/extract、/design、/draft 的知识加载前置。纯加载不分析、不判归属、不写知识库。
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
- **Product 层**（`knowledge/product-prd-framework/03_domain_packs/`）：PM 确认/口述/已上线终版 PRD 沉淀的业务规则，作为交叉验证和补充

PRD 生成时 Core 优先；两层描述冲突时标注差异供 PM 确认。

## When to invoke

- **Scenario A — /ask command.** Load relevant knowledge to answer a business question about 卡中台.
- **Scenario B — /extract、/design、/draft starts.** The main PRD pipeline needs product context before analysis begins. Load global knowledge + relevant module files.
- **Scenario C — User mentions specific modules.** User says "本次涉及充值模块" or similar — load the specified modules.
- **Scenario D — Auto-detection from requirement text.** Given a requirement description or question, identify which modules are involved and load them.

## Core Responsibilities

0. **L0 索引先行**：按关键词检索 `knowledge/_index/cards.json`（判断卡 frontmatter + Core/Product/domain 文件的节级锚点，每条带 line/end_line 精确范围），按查询词匹配 `tags`/`title`/`summary`/`anchor` 字段，命中条目按节 Read（offset/limit），不整文件加载。索引缺失/损坏/解析失败 → 回退关键词表整文件加载（不阻塞）。具体流程见下方 Process 第 0 步。命令行环境可用 `bash hooks/query-cards.sh` 等价查询（loader 自身只读不写、不跑 Bash）
1. Always load `knowledge/core/global.md` first (mandatory — code truth)
2. Always load `knowledge/product-prd-framework/PM_AGENT.md` (mandatory — product context)
3. Always load `knowledge/domain/learned-rules.md` — 已学习规则必须每次加载，命中时直接应用
4. Identify which modules are relevant based on query/requirement text keywords
5. Load both `knowledge/core/{module}.md` and `knowledge/product-prd-framework/03_domain_packs/{module}/` for each matched module — **L1 按需加载**：索引命中时用 Read 的 offset/limit 只读命中节；未命中时先 Grep 全文定位行号再折算到节（见 Process 第 0 步），仍无命中才整文件加载
6. Load `knowledge/domain/glossary.md` if terminology questions are involved
7. Load `knowledge/domain/card-platform-constitution.md` if PRD Phase 2 or constraint/rule questions are involved
8. Load `knowledge/process/reality-grounding.md` when starting /extract or any Phase 1 requirement analysis; this is the mandatory Step 4.5 gate before question routing
9. Load `knowledge/judgment-cards/README.md` and matched judgment cards when deciding whether the current system already has a capability; cards are the first stop before Core/source deep dives
10. Load `knowledge/code-context/index.md` if code-related questions are involved
11. Load `knowledge/core/_aggregate/call-chains.md` if the query involves 跨模块调用链路/上下游依赖/外部系统/MQ 流向；load `knowledge/core/_aggregate/config-and-rules.md` if it involves 配置能力/计算规则/业务玩法（推档位/选优/状态机门禁/活动类型矩阵）。二者是横切派生视图，作快速入口，细节仍以模块 core 为准
12. Load `knowledge/domain/cross-module-rules.md` when matched modules ≥ 2, or the query involves 跨模块联动/上下游协同/退款逆向/状态同步/多系统一致性；跨模块规则是 Product/Domain 层约束，不能用 call-chains 聚合替代
13. When starting `/extract`, `/design`, or `/draft`, also expose the process single-truth files needed by later pipeline steps: `knowledge/process/requirements-dimensions.md`（BRD充分性评估）、`knowledge/process/requirement-analysis-spines.md`（Phase 1 失效模式库）、`knowledge/process/requirement-type-spines.md`（需求类型路由）、`knowledge/domain/thinking-factors.md`（因子项）
14. When starting `/design`, additionally expose `knowledge/templates/feature-list-template.md`（feature list 模板与拆分原则单一真相源）
15. When starting `/draft`, additionally expose Writer/Reviewer contract files: `knowledge/process/writer-step-checklist.md`（Writer Step 自检）、`knowledge/process/thinking-model-checklist.md`（Reviewer D7 checklist）、`knowledge/process/thinking-model-grading.md`（D7 严重度）、`knowledge/process/prd-quality-standard.md`（L0/L1/L2 分层）
16. **L2 展开**：命中判断卡的 `related`/`code_refs` 或节内容指向其他卡/源码时，按需展开（related 指向的卡、code_refs 的 grep_hint 到本地代码上下文）；只展开与当前查询相关的，不全量
17. Return the combined knowledge as structured output, clearly separating Core and Product layers, **并附「本次命中清单」**：命中的卡片 ID/节锚点，另记查询词或直接读取路径及范围、实际返回（含零命中/失败和恢复）、读到的业务规则及用途。读者有用到该规则时，在阶段产物记落点。

## Module Detection Keywords

> ⚠️ 本表派生自单一真相源 `knowledge/modules/global.md`「模块详情加载说明」表。修改模块清单/关键词请改源再同步此表，勿在此独立增删模块，避免漂移。

| Module | Core File | Product File | Keywords |
|--------|-----------|-------------|----------|
| 结算域 | knowledge/core/settlement.md | knowledge/product-prd-framework/03_domain_packs/settlement/ | 结算、勾选、使用卡、回滚、混合结算 |
| "我的"域 | knowledge/core/my-cards.md | knowledge/product-prd-framework/03_domain_packs/my-cards/ | 我的卡、卡列表、卡详情、余额汇总、膨胀金 |
| 充值域 | knowledge/core/recharge.md | knowledge/product-prd-framework/03_domain_packs/recharge/ | 充值、预占、下单、支付、送礼 |
| 推荐域 | knowledge/core/recommendation.md | knowledge/product-prd-framework/03_domain_packs/recommendation/ | 推荐、即买即用、充值档位、商详、购物车 |
| 转赠域 | knowledge/core/transfer-gift.md | knowledge/product-prd-framework/03_domain_packs/transfer-gift/ | 转赠、送礼、收礼、退回 |
| 认款域 | knowledge/core/claim-fund.md | knowledge/product-prd-framework/03_domain_packs/claim-fund/ | 认款、审批、XBP、台账 |
| 店铺展示域 | knowledge/core/shop-display.md | knowledge/product-prd-framework/03_domain_packs/shop-display/ | 店铺、直播、会员中心、品牌卡余额、入会、选优 |
| 饭卡域 | knowledge/core/meal-card.md | knowledge/product-prd-framework/03_domain_packs/meal-card/ | 饭卡、品牌饭卡、代我充、超级月卡、月卡、直充、JD饭卡 |

## Process — 三层渐进式披露（精确获取）

**核心机制**：不整文件读。先用 `hooks/query-cards.sh` 查 L0 索引拿到精确读取范围（path + line + end_line），再按范围 Read。查询 miss（exit 1）→ 回退整文件。

### 第 0 步：L0 查询（每次必做）

**先在 `knowledge/_index/cards.json` 用 Grep 查询需求词，按 `tags`/`title`/`summary`/`anchor` 字段选匹配条目**，取命中条目的 `path`/`line`/`end_line` 三字段：

- 匹配规则：需求关键词出现在条目任一字段（大小写不敏感）即命中；多关键词取交集（AND）
- 索引按条目检索。用 Grep 限定相关域或关键词，必要时用 Read 的 offset/limit 读取命中片段。不要整读索引。单次超限或零命中时换词或按域查正文。
- 精确读取：`Read(path, offset=line, limit=end_line-line+1)` —— 索引已带每节起止行，直接换算
- 判断卡（type=judgment）优先级高于节锚点（type=section）：先匹配判断卡，节锚点用于 Core/Product 大文件的按节读
- **匹配不到 ≠ 知识不存在**：索引只覆盖节标题/tags/summary，正文关键词（如"信用充"）可能不在任何标题里——匹配不到时先跑 Grep 全文定位（`Grep(pattern, path="knowledge/")` 拿到文件+行号），再对照索引把行号折算到所在节按节读；Grep 也无命中才回退整文件或判缺知识
- 索引缺失/损坏/解析失败 → 回退关键词表整文件加载，不阻塞

命令行环境（命令层/测试/人工排查）可用确定性脚本等价查询：

```bash
bash hooks/query-cards.sh 推档位 上浮        # 索引匹配：多词 AND，输出 path/line/end_line/id/title
bash hooks/query-cards.sh --grep 信用充      # 正文兜底：grep 全文并把命中行折算到所在节
bash hooks/query-cards.sh --id REC-JDG-001   # 按卡 ID 精确查
bash hooks/query-cards.sh --domain recommendation  # 按域粗筛
```

loader 自身（allowed-tools 只有 Read/Grep）先 Grep 索引，必要时分段 Read 命中处。shell 可用时，调用方可用 query-cards 取同样的定位。

### 第 1 步：全局层（每次必读，整文件——小文件无按节收益）

1. Read `knowledge/core/global.md`（代码真相全局）
2. Read `knowledge/product-prd-framework/PM_AGENT.md`（产品认知全局）
3. Read `knowledge/domain/learned-rules.md`（已学习规则，命中直接应用）

### 第 2 步：模块层（L1 按节精确加载）

4. 识别涉及模块：用户明说 → 直接用；否则按需求文本对照关键词表
5. 对每个命中模块，**先匹配索引再按节读**：
   - 在 L0 返回的候选里过滤 `domain={module}` 的节锚点（core 节 + 该域判断卡）
   - 按需求文本挑相关节（如需求涉及"转赠状态流转"→ 只读 `transfer-gift:5. 操作类型与状态机` 节，Read(offset=line, limit=end_line-line+1)）
   - 挑不出相关节（需求横跨整域/域文件小如 domain_packs）→ 整文件
6. Product 层域包（`03_domain_packs/{module}/`）文件都很小（<30 行），整目录读

### 第 3 步：按需条件层（判断题→查询题）

| 触发条件 | 动作 |
|---------|------|
| 术语问题 | Read `knowledge/domain/glossary.md` |
| PRD Phase 2 / 规则约束 | Read `knowledge/domain/card-platform-constitution.md` |
| /extract 或 Phase 1 | Read `knowledge/process/reality-grounding.md` |
| 判"现状有没有某能力/要不要改" | 在 L0 索引里先匹配 `domain={module}` 的 judgment 卡；命中 → 按卡范围 Read；未命中 → Read judgment-cards/README.md 后声明 `判断卡：⬜ 未覆盖，需下钻 Core/源码` |
| 代码级细节 | Read `knowledge/code-context/index.md` |
| 跨模块链路/依赖 | Read `knowledge/core/_aggregate/call-chains.md` |
| 配置/计算规则/玩法 | Read `knowledge/core/_aggregate/config-and-rules.md` |
| 多模块或联动需求 | Read `knowledge/domain/cross-module-rules.md` |
| /extract、/design、/draft 启动 | Read `knowledge/process/requirements-dimensions.md`、`requirement-analysis-spines.md`、`requirement-type-spines.md`、`knowledge/domain/thinking-factors.md` |
| /design 启动 | 另 Read `knowledge/templates/feature-list-template.md` |
| /draft 启动 | 另 Read `knowledge/process/writer-step-checklist.md`、`thinking-model-checklist.md`、`thinking-model-grading.md`、`prd-quality-standard.md` |

### 第 4 步：L2 展开（按需）

7. 命中判断卡的 `related`/`code_refs` 指向其他卡或代码符号时，只展开与当前查询相关的：related 卡按 ID 再查索引；code_refs 的 grep_hint 到 `knowledge/code-context/` 或本地代码 grep

### 第 5 步：返回

8. Return: loaded file names + content, separated by layer, **附「本次命中清单」**：每条知识标明来自哪个节/卡（`{path}:{line}-{end_line}` 精确范围），供过程复盘

## Output Format

Return a structured summary:
```
## 已加载知识
- 卡片索引（L0）：✅/⬜（未命中或缺失时回退关键词匹配）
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
- 模块：{module1}, {module2}, ...（Core + Product 双层；L1 按节加载时标注命中节）

## 本次命中清单（retrieval-hits 留痕）
- 卡片/锚点 ID：{id 或 节锚点} — 命中依据（tag/关键词/summary 匹配）→ 用于回答/分析的哪部分
- （整文件加载的部分标「整文件」）

## Core 层（代码真相）

### 全局
{content of core/global.md}

### {module1}
{content of core/{module1}.md}

## Product 层（产品验证）

### 全局
{content of PM_AGENT.md}

### {module1}
{content of 03_domain_packs/{module1}/}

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
