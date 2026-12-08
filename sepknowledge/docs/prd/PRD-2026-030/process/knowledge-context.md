# SEP知识加载上下文 — PRD-2026-030

状态：已读取材料的原文快照已保存；完整知识加载前置与架构实时核验尚未完成。
日期：2026-10-27。需求基线为 `../extract/original-input.md`，不使用先前Desktop草稿作为输入。

## 新鲜度告警

| 来源 | 状态 | 使用限制 |
| --- | --- | --- |
| 系统全景、架构、能力矩阵、迁移状态、模块资料 | TTL到期 | 仅定位线索；不能证明现有组套、父子单、分摊或部分退分能力 |
| 代码上下文、能力贯通线、前端档案 | TTL到期，且本轮尚未完整加载 | 未完成指定release核验，不写当前链路/字段/入口已确认 |
| 产品定位 | AI推断待PM确认 | 作为最小范围判断依据，不视为用户确认 |
| 已学习规则 | 代码提取待PM确认（weak） | 保留等级，不升级为已确认 |
| 宪法、域规则、跨模块规则、术语 | kb-status标不过期 | 摘要存在回滚例外差异，涉及实现须与当前代码核对 |
| 状态表本身 | 上次TTL扫描为2026-08-18 | 扫描日期不等于本次实时取证日期 |

## 已加载知识及内容块

每项下面均有内容摘述，完整原文位于四份配套快照；不是只打勾。
所有原始置信标记与理想示例均保留。快照不会将过期知识转换为现网事实。

### K01 _meta/kb-status.md

新鲜度状态表；状态列优先，过期内容不能证明当前能力。

状态：状态表自身扫描日期为2026-08-18。读取范围：全文。[原文内容块](knowledge-global.md#K01)。

### K02 domains/finance/knowledge/system-overview.md

系统全景线索；兑换单不等于商城/ERP履约单。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-global.md#K02)。

### K03 domains/finance/knowledge/learned-rules.md

已学习规则保留原标记，不能当作用户批准的新决策。

状态：待PM确认/weak，保留原标记。读取范围：全文。[原文内容块](knowledge-global.md#K03)。

### K04 domains/finance/knowledge/product-scope.md

本方范围与不做什么；产品定位仍标AI推断待PM确认。

状态：待PM确认/weak，保留原标记。读取范围：全文。[原文内容块](knowledge-global.md#K04)。

### K05 domains/finance/knowledge/constitution.md

资产操作约束；摘要中的回滚表述须与已发放例外核对。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-global.md#K05)。

### K06 domains/finance/knowledge/business-rules.md

域业务规则原文；现状实现须以指定release基线核验。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-global.md#K06)。

### K07 domains/finance/knowledge/glossary.md

术语归属与多后端概念，避免把SKU当唯一子品明细。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-global.md#K07)。

### K08 domains/finance/knowledge/cross-module-rules.md

XM-9现金/物流外部职责，积分回原扣减后端；不能用整笔冲正推断部分退分契约。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-global.md#K08)。

### K09 domains/finance/knowledge/requirement-judgment-cases.md

需求判定案例索引；没有读取独立案例卡，不将索引当案例本体已加载。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-framework.md#K09)。

### K10 domains/finance/knowledge/requirement-analysis-spines.md

先扫描幂等、失败路由、逆向职责、集合化与扩量失效模式。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-framework.md#K10)。

### K11 domains/finance/knowledge/requirement-type-spines.md

按消费写、状态流转、计算及查询分别选检查路径。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-framework.md#K11)。

### K12 domains/finance/knowledge/factor-index.md

因子定位导航，不把索引命中当详解已加载。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-framework.md#K12)。

### K13 domains/finance/knowledge/gap-judgment.md

复用/配置展示/要改底层三档，须完整能力清单与独立对抗。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-framework.md#K13)。

### K14 common/knowledge/requirements-dimensions.md

需求分解通用维度，提取八维完整记录。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-framework.md#K14)。

### K15 domains/finance/knowledge/requirements-dimensions-domain.md

积分商城域维度补充。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-framework.md#K15)。

### K16 common/knowledge/backend-logic-checklists.md

纯后端计算与外部集成仍须校验资损、幂等、对账及伊藤影响。

状态：按kb-status对应状态读取，保留原文确认等级。读取范围：全文。[原文内容块](knowledge-framework.md#K16)。

### K17 domains/finance/knowledge/thinking-factors.md

本次Read：消费核销CN1–CN11及邻近内容；理想示例不是实现证据。

状态：方法论因子；不证明现有代码能力。读取范围：60–122。[原文内容块](knowledge-framework.md#K17)。

### K18 common/knowledge/thinking-factors-generic.md

本次Read：计算C1–C7。

状态：方法论因子；不证明现有代码能力。读取范围：19–38。[原文内容块](knowledge-framework.md#K18)。

### K19 common/knowledge/thinking-factors-generic.md

本次Read：状态机SM1–SM6。

状态：方法论因子；不证明现有代码能力。读取范围：195–214。[原文内容块](knowledge-framework.md#K19)。

### K20 common/knowledge/thinking-factors-generic.md

本次Read：补偿COMP1–COMP3。

状态：方法论因子；不证明现有代码能力。读取范围：277–289。[原文内容块](knowledge-framework.md#K20)。

### K21 applications/exchange/knowledge/responsibilities.md

兑换模块职责边界，知识已TTL到期。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-applications.md#K21)。

### K22 applications/exchange/knowledge/business-rules.md

已发放后不能无条件回滚；ERP消息驱动取消/退款；现金处理在外部。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-applications.md#K22)。

### K23 applications/exchange/knowledge/common-risks.md

兑换历史风险与未确认项原样保留。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-applications.md#K23)。

### K24 applications/point-pay/knowledge/responsibilities.md

积分支付与扣减凭据职责，非现金退款执行方。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-applications.md#K24)。

### K25 applications/point-pay/knowledge/business-rules.md

扣减/回滚幂等及一扣一回摘要，不能直接视为多次部分退分承诺。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-applications.md#K25)。

### K26 applications/point-pay/knowledge/common-risks.md

渠道超时、回滚失败等风险；机制仍待实时取证。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-applications.md#K26)。

### K27 applications/ware-stock/knowledge/responsibilities.md

商品与库存模块职责，主数据、缓存与活动库存须区分。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-applications.md#K27)。

### K28 applications/ware-stock/knowledge/business-rules.md

库存、归还与商品类型规则；不要由组套需求自动扩大权益取消权限。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-applications.md#K28)。

### K29 applications/ware-stock/knowledge/common-risks.md

分片库存不同路径、最终一致及动态配置盲区原样保留。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-applications.md#K29)。

### K30 domains/finance/knowledge/architecture/overview.md

架构全景仅作线索，非当前现网确认。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-architecture.md#K30)。

### K31 domains/finance/knowledge/architecture/capability-map.md

定位兑换、查询、取消及退款代码锚点的过期能力矩阵。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-architecture.md#K31)。

### K32 domains/finance/knowledge/architecture/migration-status.md

迁移与双链路线索，不能未经release核验承诺当前切量状态。

状态：TTL到期，待实时核验。读取范围：全文。[原文内容块](knowledge-architecture.md#K32)。

### K33 能力贯通线 indexes/disambiguation

实际节级Read 941–1252行，退款、兑换、扣积分、查询及库存索引命中；消歧强调兑换方向、门面/账本、积分多后端。状态TTL到期，仅用于定位。[原文内容块](knowledge-graph-excerpt.md)

## L0命中与展开记录

以下为前段会话已观测的检索结果，不新增假定命中行号。

| 查询 | 已观测结果 | 已展开内容 |
| --- | --- | --- |
| 虚拟组套，limit 8 | 未命中 | 显式回退全局、相关模块整文件；未命中不等于无能力 |
| 退款，domain exchange，limit 6 | exchange-business-rules-031/032/033/034 | 已读取exchange规则全文，区分ERP状态消息、现金外部职责和积分处理 |
| 回滚，domain point-pay，limit 6 | point-pay-business-rules-008/009/010/014/015/016 | 已读取point-pay规则全文，保留幂等、时序及失败风险 |
| 因子编号CN3/CN4/CN5/CN7 | finance-factor-CN3/CN4/CN5/CN7 | 本次实际节级读取thinking-factors.md 60–122，含105–109对应定义 |
| 通用计算/状态机/补偿因子 | 已定位19–38 / 195–214 / 277–289 | 本次实际Read并保存上述三个片段 |

## 摘要冲突与限制

- 宪法/域规则的概括回滚语句与兑换模块的“权益已发放后不自动回滚”例外有差异。提取稿采用防资损约束，具体实现仍待指定基线核验。
- 一扣一回摘要既不能证明“一扣多次部分退分已支持”，也不能证明“必然不支持”。该结论只能由完整契约与调用路径取证作出。
- 跨模块规则提到新老并行/双写，但不据此要求本次新增双写；实际订单权威与路由待基线证据决定。
- 新增分摊公式、父子关系落法等均为候选建议，不写回知识库，不当作已上线事实。

## 本輪实时代码新增限制

本地指定release取证发现老架构现金退款任务确有调用支付平台的执行代码，不能把摘要“两侧从不发起现金退款”作为全局事实。尚未追清任务触发与生产启用范围；本次ERP商品售后不据此新增现金退款职责。[阶段性证据GE-07](gap-evidence-v1.md)

新退积分路径虽然有可操作积分数/回滚标识字段，已读执行仍使用原流水与原积分数；未核验门面/账本全部契约，不认定部分退分已支持或必然不支持。[阶段性证据GE-06](gap-evidence-v1.md)

## 尚未完成的知识前置/取证

- capability-graph已实际Read 941–1252行（indexes/disambiguation及邻近validation）；命中节点体尚未补齐。本轮读取记录见[阶段性取证](gap-evidence-v1.md)；该知识过期，仅作定位，不计全部贯通线加载完成。
- architecture/code-context的index、jd-sep、fin-point-mall、jifen-soa、jingbean-core、jpos.work尚未补齐本轮读取记录；相关架构定位不标已确认。
- 其余按类型路由的STK/LIM/INT/幂等等因子详解尚未补齐；现有提取稿是未审核候选清单。
- 没有完整两仓origin/release证据、gap对抗、清单审核或独立边界过滤报告。
- /draft必读标准、正式Writer-Reviewer、按需/design独立对抗及/deliver验证未执行。

## 下一步

独立调用资源恢复后先完成指定基线两仓能力清单与缺口核验，再补齐按需知识并运行独立审核。
本知识包不是进入草稿/交付阶段的通过凭证。
