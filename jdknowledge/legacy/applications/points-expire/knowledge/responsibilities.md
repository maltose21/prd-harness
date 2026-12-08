# points-expire 职责边界（京豆普通豆过期任务 + 过期 SOA）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/10-points_expire.md（代码直读）+ 源码 ~/jd-repos/points-expire。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/表名）仅作 file:line 证据，业务语言为主。

## 一句话定位

京豆**普通豆年度过期批处理系统 + 过期实时查询 SOA**：按"次年底过期"规则，遍历用户全量台账流水（当前库+历史归档+特殊归档）做 FIFO 聚合，算出每个用户应过期的普通豆数（年底余额 + 年度支出 + 12月支出），经多步任务编排（年底余额→年度收支→12月支出→总代校验→对比校验→扣除执行）后调台账系统真实扣豆，并在过期前一个月通过 APP Push 和短信提醒用户使用。是"普通豆次年底过期 + FIFO 台账聚合"规则的**最精确代码真相源**。

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 普通豆过期计算口径（次年底过期 + FIFO 三库流水聚合公式） | points-expire | UserYearStatisticsCalcHandler.java:325-336；JingBeanExpireBeansCalcServiceImpl.java:99-102 |
| 过期计算中间结果（user_year_balance 过期信息表） | points-expire | UserYearBalanceMapper.xml；UserYearBalanceEntity.java |
| 过期提醒推送日志（message_push_log） | points-expire | message_push_log 表；MessagePushLogStatusEnums.java |
| 短信区间匹配规则（过期数命中区间→短信模板ID） | points-expire | ConfigurationServiceImpl.java:76-97（checkSmsPushThreshold/getTaskPlanIdByExpireBean，BR-EXP-018） |

> 注：本仓**不持有京豆主账本**。京豆余额/真实扣豆/台账流水的 SoT 在京豆台账系统（balance 域 / marketingbeans）。本仓只读访问台账流水/账户，真实扣豆经 JSF 落台账。本仓持有的是"过期数如何从台账流水算出来"的规则与中间结果。
> **短信区间配置数据本身非本仓 SoT**：区间配置表 `configuration` 在 jingBeanJpos 库（jpos 中台/jifen-soa 系统所有），本仓仅 selectByKey 只读消费（@DataSourceRouter("jingBeanJposRead")）。本仓持有的是"命中区间→取模板ID"的匹配规则，不持有区间阈值数据；改区间阈值须找配置归属方。

## 做什么（职责清单）

- **年底普通豆余额计算（次年底过期规则的根）**：遍历过期年份截止 12-31 23:59:59 的全量台账流水（当前库+历史归档+特殊归档），按 (pin, transactionCode, amount) 去重后累加普通豆金额得年底结余。[BR-EXP-003/004]
- **年度支出 + 12月支出统计**：年度任务统计次年1月至上月底支出（1-11月），12月任务单独统计 12-01~12-31 支出（年度任务不含12月）。[BR-EXP-002] 之外的 12 月特殊时序见 business-rules。
- **过期豆公式计算与落库**：预计过期数 = 年底余额 + 年度支出(负) + 12月支出(负)，<=0 标"无过期京豆"。[BR-EXP-001]
- **扣除前支出对比校验**：开关开时，本地计算支出与用户月度统计服务逐月对比，不一致拒绝扣除并业务告警。[BR-EXP-012]
- **过期扣除执行（调台账真实扣豆）**：调台账普通豆消费扣豆，余额不足按 min(余额,过期数) 扣到 0，含过期窗口期防超扣补偿（仅主站）。[BR-EXP-010/011]
- **总代用户永不过期校验**：注册类型为总代的用户标记永不过期、不参与扣除。[BR-EXP-014]
- **过期豆实时查询 JSF SOA**：对外提供按用户实时查当前预计过期普通豆数。[BR-EXP-015/016]
- **过期前 APP Push + 短信提醒**：过期前一个月触发，按过期数分大/小文案模板、命中金额区间才发短信，3 天去重、白天时段、重试上限。[BR-EXP-017~024]
- **多积分类型支持**：主站/京喜/体育/伊藤/青绿/碳/7鲜/首航/天地汇等 13 个积分类型枚举，通过 yearOffset 控制过期哪一年。[BR-EXP-002/007]
- **分库分表遍历 + 限流并发 + 失败重试任务族**：按 pin.hashCode 路由分库分表，令牌桶限流 + 线程池 + CountDownLatch 编排；每个核心任务配独立重试任务。[BR-EXP-025/030]

## 不做什么（边界）

- 不持有京豆主账本、不做余额记账（真实扣豆/余额读写经 JSF 落台账系统 balance 域）
- 不做营销豆过期扣减（营销豆过期归 marketingbeans；本仓仅在推送口径上合并查询营销豆将过期量，不影响扣豆）[BR-EXP-021]
- 不做京豆发放、消费抵扣、回滚冲正（归 jifen-soa / marketingbeans）
- 不做活动规则、文案规则定义（短信区间配置数据只读自 jingBeanJpos 库归 jpos 中台/jifen-soa，本仓仅持有命中区间→取模板ID 的匹配规则；文案规则在 jifen-soa）
- 不自驱动调度（所有定时任务由调度平台 coupon-worker-platform 分片触发）

## 在组织中的位置

- **上游（触发方）**：
  - 调度平台 coupon-worker-platform → 本仓所有定时任务（继承 AbstractTaskService，按 taskShardId 分片）
  - 外部业务系统 → 本仓过期豆实时查询 JSF（PointsExpireJsfQueryFacade）
  - 运维/手动 → 本仓 HTTP 任务触发入口（/pointsExpireHandler，token + manualSwitch 双闸）
- **下游（被调方）— 全部 JSF**：
  - 京豆台账扩展服务（normalConsume 扣普通豆 / normalBalance 查普通豆余额）
  - 京豆台账服务（balance 查总京豆余额，用于推送前置校验）
  - 京豆台账营销豆服务（查近 X 天营销豆过期明细，推送口径合并用）
  - 用户月度统计服务（月度收支列表对比 / 当月支出）
  - 用户信息服务（总代注册类型校验 / 取手机号 / 发短信）
  - JMQ（发 APP Push 消息）、JimDB（过期信息缓存 + 推送去重锁）、DUCC（运行时开关/阈值）

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
- 普通豆/营销豆豆种差异 → ../../domains/finance/knowledge/bean-types.md
