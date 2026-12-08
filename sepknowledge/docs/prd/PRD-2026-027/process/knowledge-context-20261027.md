# 2026-10-27 完整流程知识加载记录

适用：PRD-2026-027；PRD-2026-028 通过其同名索引消费本记录。只记录本轮知识准备，不改变知识库。

## 新鲜度告警

依据 `_meta/kb-status.md` 的状态列，系统全景、架构、能力贯通线、代码上下文和三个应用模块均存在 TTL 到期告警。它们仅用于搜索线索，不能独立支撑现状或 gap。Constitution、业务规则库和思维框架按状态表未过期；其中代码事实仍以当前 release 为准。learned-rules 标 weak，不可当用户已确认的业务意图。

实时代码基线：jd-sep `8f5e15b7e2dab9bc4415dcdb99acedb6f9728940`；fin-point-mall `d0e737787f8c1833053946e21ae08db188eb62f2`。codegraph 索引存在，但新链路图中的提单构造起始行为224，当前 release为228；图只能定位候选影响面，不能直接引用其行号作为 release 证据。未修改索引、未运行知识同步。

## L0 渐进加载

实际运行 `query-cards.sh 兑换 提单 --limit 5`：命中 XM-6、TR8、TR9、TR10、CN5。命中内容分别用于提交后资源执行的信任边界、逐项传标和历史空值、取消/回滚的职责辨别。

实际运行 `query-cards.sh 门店 --domain ware-stock --limit 5`：无命中。显式降级：门店规则不由 L0 补全，使用此前已全文加载的库存模块规则及本轮 release/SDK 取证；不把无命中解释为库存侧没有该能力。

## 关键知识内容及实际用途

- `system-overview.md`：兑换入口与兑换执行不同；京东订单创建、现金支付、履约不可混为同一事件。用于两需求共同的职责和术语护栏。
- `learned-rules.md`：只用于提示需自查的关联与既有边界，不把 AI 学习层当用户批准。
- `constitution.md`：积分商城只承担本方产品能力；现金退款和物流履约不在本次设计范围。
- `product-scope.md`、`glossary.md`：兑换单不同于京东内单；库存与支付为上下游协作，不能为了补齐消息而替外部系统设计取消和退款。
- `business-rules.md`：幂等兑换、提交失败补偿、现金待支付、九种兑换状态和四种配送方式。当前代码已复核九状态；不把已有“待支付”删成“兑换中”。
- `cross-module-rules.md`：六个订单子域需自查；入口统一分流；提交失败补偿与主动取消分开。活动库存与本次通下库存域不得混为一项改造。
- `requirements-dimensions.md`、域维度文件：检查商品类型、架构分流、现金分支、存量和失败处置；不机械铺开所有业务线。
- `requirement-analysis-spines.md`：先证伪再建构；两需求必须检查幂等、外部失败和放大存量坑；028 新增消息会与已有同步返回、反查、生命周期消息竞争。
- `requirement-type-spines.md`、`factor-index.md`：027 消费写，叠加集成/bug；028 状态流转，叠加集成/bug/定时确认。库存 STK、传标 TR、状态 SM、补偿 COMP、逆向 CN5、外部 INT 为命中因子；不造第五种主类型。
- `gap-judgment.md`、`requirement-judgment-cases.md`：必须查全两仓和完整枚举，优先复用既有按请求标识反查、兑换中和待支付。判改底层仍须独立对抗，当前未过此闸。
- `architecture/overview.md`、`capability-map.md`、`migration-status.md`：老链路落实到 jd-sep web-soa；新增消息涉及 web-mq、确认任务涉及 web-worker；新链路在 fin-point-mall。不把迁移灰度改成新迁移项目。
- `architecture/capability-graph.yaml`：只读 indexes/disambiguation（941–1251），命中 exchange-submit/query/cancel、payment、logistics-fulfillment、stock-manage；未读取整个节点体，贯通线拼装尚待补齐。不能据此声称所有前后端影响已查全。
- `backend-logic-checklists.md`：集成需明确幂等、未知结果、可信回调/去重/乱序、对账和伊藤；bug 需复现、回归、漏测分析、存量处置；任务需逐单续跑和结果可观测。真正原因不明的历史漏测不编造归因。
- `business-language-guide.md`、`prd-standard.md`、输出格式与无代码规则：PRD短、业务语言；技术证据仅放 process/design；独立审核不能被自检替代。

## 未完成的知识下钻

能力贯通线命中节点体、代码上下文锚点的完整下钻、与金额回补相关的余额底座取证尚未完成。027 不新增扣分；028 本轮未决定自动冲正，不据过期摘要宣称外部有取消或二次扣分能力。

本记录为知识加载内容摘要，不是“所有清单都已完成”的勾选表。主流程已读文件来源包含压缩前实际读取；本轮新增架构、业务规则、跨模块和后端对照表均有工具读取记录。后续独立审查必须另附自己的真实读取清单。
