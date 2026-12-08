# jingbean-core common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `JingbeanBaseServiceImpl.checkBeanBalanceParam`：余额查询参数缺失会失败，PRD 不能省略 pin/业务来源等必要条件。
- `RuleQueryApiImpl.buildCacheKey`：规则缓存 key 与站点渠道有关，跨渠道修改要考虑缓存污染。
- `JingBeanDeductionFacade.deductionRuleCalcAndSplit`：SKU 维度拆分是资损关键，不能只验整单金额。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。
## [TRD-批次3-jingbean-core]

- TRD-2026-H2-12-扣豆空回滚：rollback先到、prepare后到会形成悬挂；必须通过`txId`级空回滚标记阻止后续扣豆继续发生。
- TRD-2026-H2-8-core回滚故障复盘：查询到扣减流水不等于扣豆事务已提交，隐藏/不可见流水需结合事务状态判断，否则会误回滚或卡单。
- TRD-2026-H1-7-回滚接口新架构：新回滚方法属于资产类接口，错误码、超时、限流、调用量和灰度验证需要和调用方一起写入PRD。
- TRD-2025-Q4-扣负试算设计：扣负试算与正式扣减不能混用；试算通过后仍需说明正式扣减失败、重复请求和补偿路径(业务描述未代码确认)。
- TRD-2025-Q3-14-取消挽单验资：旧TRD提到的`JingbeanJsfServiceImpl.validateJingBeanAward`未在当前`jingbean-core`源码定位，若PRD复用该说法需先让研发确认。
- TRD-2026-H1-31-优惠券风控设计：领券风控若放在扣积分之后，失败会放大积分回滚积压和用户进线风险，需优先前置拦截。

## [TRD-批次5-jingbean-core]

- TRD-2025-Q2-35按非唯一索引更新会产生间隙锁，多个积分类型并发更新同一pin/date/statType时会增加死锁概率。
- TRD-2026-H1-12外部权益系统不支持幂等且返回1004时，如果仍判定为失败，会造成过期退MQ持续积压和到账延迟。
- TRD-2025-Q1-10应急预案提到`updateTransLog`但当前jingbean-core源码未定位该方法，PRD不得把它写成已存在接口。
