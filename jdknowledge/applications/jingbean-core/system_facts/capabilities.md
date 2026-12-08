# jingbean-core capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jingbean-core` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆余额与账本查询

- 业务说明：对外提供用户京豆余额查询和基础账本响应。
- upstream：
- jifen-soa
- marketingbeans
- point-shop-sep-score [需确认具体调用场景]
- downstream：
- MySQL/账本存储
- Redis/本地缓存

### C2. 京豆抵扣规则计算

- 业务说明：按站点、渠道、用户规则计算可用豆并拆分到 SKU/费用维度。
- upstream：
- 订单抵扣试算与结算调用方
- downstream：
- bean-deduction-rule 规则配置
- 活动规则缓存


## 能力地图候选

- capability_name：京豆核心账本余额与抵扣计算
- primary_repo：`jingbean-core`
- domain：`finance`
- source_facts：`applications/jingbean-core/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md
## [TRD-批次3-jingbean-core]

- TRD-2026-H1-7-回滚接口新架构要求消费侧补充“包装回滚接口”能力：对外服务新增回滚方法，本仓补齐试算接口影响面与回滚监控口径。
- TRD-2026-H2-12-扣豆空回滚补充TCC防悬挂能力：prepare与rollback围绕同一`txId`互斥，空回滚标记阻止后到的扣豆一阶段继续执行。
- TRD-2026-H2-8-core回滚故障复盘补充异常回滚诊断能力：回滚查到不可见扣减流水时，需进一步判断扣豆事务提交状态再决定是否回滚。
- TRD-2025-Q3-2-挽单试算设计补充取消/改单场景能力：挽单只沉淀“试算利益点与前台展示”边界，不把订单修改流程整体归入本仓(业务描述未代码确认)。
- TRD-2025-Q4-抵扣问题修复补充4合1抵扣能力边界：本仓承接抵扣计算/拆分调用，抵扣规则配置本身归bean-deduction-rule。
- TRD-2026-H1-31-优惠券风控设计补充消费侧前置风控协同：风控应在领券/扣积分前拦截，避免失败后再触发大批量回滚。

## [TRD-批次5-jingbean-core]

- TRD-2025-Q1-10 jingbean-core承担积分兑京豆的核心交易、失败日志查询和发/扣豆动作编排能力。
- TRD-2025-Q2-35死锁修复要求核心链路优先使用唯一键或id定位更新，避免非唯一索引导致间隙锁。
- TRD-2026-H1-12退款到账延迟要求取消订单流程中积分回滚、资格回滚、库存回滚均具备幂等语义。
