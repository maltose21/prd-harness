---
name: sep-knowledge-loader
description: 按查询/需求关键词识别涉及哪些积分商城模块，加载对应知识文件，返回按层标记的结构化上下文（代码来源事实 vs 学习/产品层）。这是 /ask、/extract、/design、/draft、/prototype 的知识加载引擎，纯加载不分析、不判归属（判归属是 architecture-mapper）、不写知识库。
when_to_use: |
  - /ask 命令：回答积分商城业务问题前，先加载相关知识
  - /extract 启动：先加载全局、模块、learned-rules、product-scope、gap 判定、思维框架与架构上下文，供 Phase 0/1 判定
  - /design 启动：先加载 gap 判定、失效模式、架构/code-context，供五段证据链查证
  - /draft 启动：加载全局、相关模块、product-scope、gap 判定、思维框架、PRD 标准、来源标注与业务语言指南，供 PRD 分析和写作
  - /prototype 启动：加载 frontend-context、design-tokens 与 capability-graph 入口锚
  - 用户粘贴需求文本待分析，或指定"本次涉及兑换模块"
  - 涉及跨仓关系/系统边界/前后端影响面，需加载架构与能力贯通线文件
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep"]
---

# knowledge-loader — 知识加载

按查询/需求识别相关模块，加载对应知识文件，返回按层标记的结构化上下文。纯加载，不分析、不写知识库。

## 模块检测关键词

| 模块 | 文件 | 关键词 |
|------|------|-------|
| 积分兑换 | applications/exchange/knowledge/ | 兑换、换购、积分换、exchange、商品兑换、下单、取消、订单 |
| 商品与库存 | applications/ware-stock/knowledge/ | 商品、SKU、库存、上下架、活动、活动商品、库存分片、预占 |
| 积分与支付 | applications/point-pay/knowledge/ | 积分支付、扣积分、回滚积分、混合支付、积分渠道、台账、京豆扣减（⚠️ 裸「积分」不单独触发本模块——几乎所有积分商城问题都含「积分」二字，按词面必误加载；「积分」仅在无其他模块命中时兜底） |

## 架构关键词

| 主题 | 文件 | 关键词 |
|------|------|-------|
| 架构总览 | architecture/overview.md | 架构、仓库、jd-sep、fin-point-mall、新老系统 |
| 能力分布 | architecture/capability-map.md | 哪个仓库、谁负责、能力归属 |
| 跨系统调用 | architecture/cross-calls.md | 调用、跨系统、RPC、MQ、JSF、接口、集成、数据同步 |
| 能力贯通线 | architecture/capability-graph.yaml | 改哪端、哪页、哪接口、前后端关联、复用还是新增、三端影响面、贯通线、定时任务、调度、异步任务、job（定时/异步类词命中时走 graph indexes 反查，也命中 L0 能力卡） |
| 迁移状态 | architecture/migration-status.md | 迁移、切换、灰度、双写 |

> **capability-graph.yaml 加载策略**：做 PRD 分析或架构查询时**只加载 `indexes` 段 + `disambiguation` 段**（反查表+消歧词典），不整篇加载 capabilities 节点体（顺指针按需展开）。命中某能力后再读该 slug 节点体。

## 流程

0. 先读 `_meta/kb-status.md` 建「新鲜度状态表」（`kb-status` 的「状态」列优先于日期计算）。`_meta/freshness.yaml` 只是状态机定义（states/transitions/TTL 规则，被 /sync-core 类流程消费），**不含实例数据**——第 0 步不需要读它，状态全部来自 kb-status。注意 kb-status 的 TTL 扫描行是上次扫描时点（可能 40+ 天前），「TTL到期」状态本身也可能过期，涉现状结论仍需实时取证兜底。
1. 读 `system-overview.md`
2. 读 `learned-rules.md`（每次必加载，命中直接应用）
3. 用户指定模块 → 直接加载
4. 自动检测 → 扫查询文本匹配上表关键词
5. 加载匹配模块 `applications/{module}/knowledge/`（存在则加载，未创建则注明）——**L0 索引收窄（渐进式披露，仅用于检索/问答/下钻场景）**：模块/规则/术语类内容先查 `domains/finance/knowledge/_index/cards.json`（规则行/术语行/原则/案例/章节锚点 + common 方法论节锚点，每条带精确 line/end_line；条数见索引 count 字段，不在此硬编码），命中条目按行范围 Read 节级内容而非整文件。命令行环境用 `bash common/hooks/query-cards.sh <业务关键词>`（RAG 通道：匹配 title/tags/summary/anchor/domain）、`--anchor <代码符号>`（Grep 通道：反查 code_anchor）、`--domain exchange`、`--arch jd-sep`（维度过滤器可与关键词叠加）。⚠️ **宽词（库存/兑换/商品这类，常命中数百卡）必须收窄后再读**：优先加第二关键词（`query-cards.sh 库存 预占`）、或加维度过滤（`--domain ware-stock`）、或 `--limit 5` 取前几张再按 related 展开——禁止宽词全量倾倒后整读。执行环境有 Bash 工具就用 `bash common/hooks/query-cards.sh`（以工具可用性判，不猜环境标签）；无 Bash 时**不要整读索引 JSON**（1000+ 卡比知识文件还大）——改用 Grep 工具直接在知识文件里查关键词定位行号（`Grep pattern="<词>" path="domains/finance/knowledge/" -n`），按命中行读上下文。**无命中/索引缺失/解析失败 → 显式声明「L0 未命中，回退整文件加载」再走原整文件路径，禁止静默跳过**。⚠️ **必加载清单不收窄**：第 1/2/7 步与第 8 步点名的文件（system-overview/learned-rules/constitution/business-rules 等）是「Phase 2 必加载全量过一遍」层——收窄只漏不省（constitution 25 行/business-rules 73 行整读成本极低），L0 收窄仅用于第 5/6 步的模块/术语检索问答与 Reviewer 遗漏检测下钻
6. 涉及术语 → 加 `glossary.md`（同样可先 L0 查 `finance-GLS-*` 术语卡）
7. `/extract`、`/draft` 或涉及规则/约束 → 加 `constitution.md` + `business-rules.md`
8. `/extract`、`/design`、`/draft` → 加 `product-scope.md`、`glossary.md`、`requirement-judgment-cases.md`（案例索引路由文件——案例本体已迁 `judgment-cards/finance-jdg-*.md` 独立判断卡，一卡一文件，命中按 line=1..EOF 整卡读，可先 L0 `--type judgment` 查）、`requirement-analysis-spines.md`、`requirement-type-spines.md`、**`factor-index.md`（全因子单表导航，必加载）**、`gap-judgment.md`、`common/knowledge/requirements-dimensions.md`、`domains/finance/knowledge/requirements-dimensions-domain.md`；多模块需求加 `cross-module-rules.md`。**因子详解按需节级加载（最小信息集）**：`thinking-factors.md`（域 297 行）与 `common/knowledge/thinking-factors-generic.md`（通用 309 行）不整读——判出需求类型/命中因子编号后（决策/状态流转/消费写/展示聚合 + overlay 形态，见 spines），在 `factor-index.md` 单表命中行查「定义位置」列定文件，再精确定位：域因子行卡 `bash common/hooks/query-cards.sh --id finance-factor-<ID>`（如 finance-factor-STK3，拿 line/end_line 直读该因子行）；通用因子（定义位置=通用/框架）用 `query-cards.sh <因子族关键词>` 查节卡（如「时间类因子」）。`/draft` 额外加 `common/knowledge/business-language-guide.md`、`common/knowledge/source-annotation-standard.md`、`common/knowledge/prd-standard.md`、`thinking-model-checklist.md`、`thinking-model-grading.md`、`writer-step-checklist.md`
9. 涉及架构 → 加 `architecture/` 文件
10. PRD 分析、`/prototype` 或涉及前后端影响面/改哪端/复用还是新增 → 加 `capability-graph.yaml` 的 `indexes` + `disambiguation` 段。`/prototype` 还必须加载 `architecture/frontend-context/design-tokens.md` + 命中的 `frontend-context/{端}/{页面}.md`；降级：文件缺/未命中 → 跳过不阻塞，但输出“未命中真实入口锚”供原型阶段补查
11. 涉及代码细节 → 加 `architecture/code-context/{repo}.md`
12. **L2 按需展开**：命中卡片的 `related` / `code_anchor` 指向其他卡或代码时，沿指针展开（related 指向的卡按行范围 Read；code_anchor 需要实锤时去 `~/jd-repos/<repo>` + `origin/release` 取证）；只展开与当前查询相关的，不全量
13. 返回并由主流程追加到 `process/knowledge-reads.md`：文件、实际已读行／章节、命中词／模块、来源层、新鲜度、repo/ref/commit、补证位置和复读理由；未读不能打勾。同版本同范围复用已有上下文并引用台账，不重复倾倒。已加载的内容块只返回实际范围，不粘全文件。命中活动类型、商户／店铺、限购／人群时必须补全对应定义与枚举后再判断，不凭相似名推断。模块详情按相关模块加载，保留小型必读规则；过期资料仅作线索，实时补证记录 `origin/release` 及commit。

**层优先级**：代码来源知识（domains/finance/knowledge + applications/*/knowledge）权威。learned/product 与之矛盾 → 标 `[⚠️ 代码/学习层不一致]`。

## 新鲜度降级规则

- `kb-status` 状态列含 `TTL到期` / `过期` / `stale` / `expired` / `需 /sync-core` / `需 /ground-check` / `可能过期` 的已加载知识源，必须进入输出的「新鲜度告警」表；禁止只在“已加载知识”打勾后把它当 `[已确认]` 使用。
- 代码事实、架构事实、前端渲染档案、能力贯通线过期：PRD 流程可继续，但该来源只能作为“待复核线索”；涉及现状/枚举/链路/入口/字段的结论，必须用 `~/jd-repos/<repo>` + `origin/release` 实时取证或运行 `/sync-core` 后才能写成已确认事实。
- 产品决策/业务规则过期：不要当场追问；在产出中按自决闸给默认判断并标 `⚠️ [代拍决策:产品]`，或建议终版后 `/distill`/`/ground-check` 复核。
- 如果过期来源与实时代码或未过期知识冲突，以实时代码/未过期来源为准，并在加载输出中标 `[⚠️ 过期知识冲突]` + 冲突文件。

## 输出格式

见 [template.md](template.md)。
