# marketingbeans capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/marketingbeans` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 营销豆逆向回滚任务

- 业务说明：对营销豆消费后的退款/退货进行异步回滚、余额更新、过期处理和缓存清理。
- upstream：
- jifen-soa 逆向/扣减链路
- 营销活动退款任务
- downstream：
- jingbean-core 余额/流水能力
- JMQ 任务
- Redis 缓存
- MySQL 分表

### C2. 营销豆过期与提醒

- 业务说明：支撑营销豆过期明细、用户过期提醒和普通豆过期查询适配。
- upstream：
- 过期提醒/查询调用方
- downstream：
- points-expire
- 短信/消息通道


## 能力地图候选

- capability_name：营销豆消费回滚与过期处理
- primary_repo：`marketingbeans`
- domain：`finance`
- source_facts：`applications/marketingbeans/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md
## [TRD-批次3-marketingbeans]

- TRD-2026-H2-18-退款退豆顺序优化新增“有效期长先退”能力要求：实际退款、退货冲正、预期过期计算三条路径必须使用同一明细顺序。
- TRD-2025-Q2-4-取消订单虚拟资产退回补充逆向过期流水查询能力：对外可返回订单逆向中营销豆过期/即将过期明细，查询接口天然幂等。
- TRD-2026-H1-7-回滚接口新架构补充营销豆回滚适配能力：线程池、统计表唯一索引和回滚文案/自定义参数属于本仓改造范围。
- TRD-2026-H2-8-core回滚故障复盘补充回滚任务诊断能力：营销豆回滚卡单需能定位扣减流水、隐藏流水和事务提交状态。
- TRD-2025-Q2-14-B商场退款扣豆补充退款扣豆锁治理线索：固定锁等待从5秒应急优化为主动释放/缩短锁时间，避免接口无效等待。
- TRD-2026-H1-40-逆向退豆过期流水展示缺少有效正文，不能作为能力事实来源，仅保留为待复查资料。

## [TRD-批次4-marketingbeans]

- TRD-2025-Q1-04沉淀能力：扣豆接口写入marketing_detail_task，后续由营销豆worker消费并物理删除，提供“请求入账+异步执行”能力边界。
- TRD-2025-Q2-28沉淀能力：营销豆回滚/扣除积压治理按任务表、问题数据、扩容、压测和过期提速统一看，不再把Q2七篇拆成相互独立能力。
- TRD-2026-H1-4沉淀能力：营销豆worker从蓝胖子迁到DongSchedule后，任务触发归调度平台，PRD需写清灰度、停启和回滚策略。
- TRD-2026-H1-8沉淀能力：work带量压测要求把扣除、回滚、过期任务的吞吐和数据库连接池作为上线前容量口径。
- TRD-2026-H2-20沉淀能力：归档迁移支持DUCC热加载migrateMonthAgo、migrateLimitSize、migrateTimeInterval和migrateStopSwitch四类操作开关。

## [TRD-批次5-marketingbeans]

- TRD-2026-H1-16过期推送要求marketingbeans-work负责圈选过期pin，并按策略最大天数改造当前固定7天的统计范围。
- TRD-2025-Q4有效期处理要求营销豆台账区分可用余额、冻结/不可用余额和过期余额，过期或提现失败不能混淆账户状态。
- TRD-2025-Q1-26/T-Q2-35死锁材料要求营销豆台账具备并发回滚拦截、幂等判重和统计唯一键更新能力。
