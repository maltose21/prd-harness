# jpos.work 核心数据模型与状态机（data-model）

> 单应用数据模型/状态机事实层。来源：docs/training/arch-analysis/12-jpos_work.md（§5/§8）。
> 本仓直连三类库，**对这些表是读写同步方而非产权方**（真源归账户/豆池/活动域，见 responsibilities SoT 注）。
> 保留字段技术名/表名作 file:line 证据。

## 核心表结构

### business_task（豆池扣减任务，京豆台账分库 ×2）
> BusinessTask.java；BusinessTaskMapper.xml。分库数 jingbean.db.num=2。

| 字段 | 含义 |
|------|------|
| Id | 主键 |
| TransactionCode | 交易码 |
| Pin | 用户标识 |
| BusinessId | 豆池标识 |
| Amount | 扣减金额 |
| AccountType | 账户类型（1 用户 / 2 公司，Constants.java:9-10） |
| BusinessStatus | 任务状态（0/1/2/3，见下方状态机） |
| businessCount | 累计执行次数（用于失败退避，无熔断上限） |
| UpdateDate | 更新时间（失败时推后做退避） |
| BusinessBill1/2 | 业务单据 |
| TopBusinessID/SecondBusinessID/OrgId | 归属（一二级业务/机构） |

### businessaccounts（豆池余额表，豆池管理库 thjingbean_manage 单库）
> BusinessAccountVo.java；BusinessAccountsMapper.xml:9-20。

| 字段 | 含义 |
|------|------|
| Id | 主键 |
| Balance | 豆池余额（**可扣成负，无下限校验**，BR-JPW-08） |
| PoolManage | 是否参与池扣减开关（扣减门控依据，≠1 跳过，BR-JPW-06） |
| forceBalance | 强制余额标记（比对范围依据，BR-JPW-21） |
| TotalBalance | 总额（POP 比率预警分母，BR-JPW-44） |
| AlarmBalance | 报警线（BinLake 阈值报警依据，BR-JPW-31） |
| BeginDate / EndDate | 起止时间 |
| is_marketing | 营销豆标记（普通豆/营销豆同库区分，仅旁证不计算） |
| marketing_effective_days | 营销豆有效天数（仅旁证，算法在账户/发放域） |
| relation_bean_pool_id | 关联豆池 |
| UpdateDate | 更新时间（比对仅扫最近 N 天更新，BR-JPW-21） |

> 注：普通豆/营销豆在同一余额表用 is_marketing 区分，与项目知识库"同库记账、规则分治"一致；本仓不涉及营销豆有效期/分桶算法。

### task（用户明细任务，京豆台账分库 ×2）
> TaskMapper.xml。MQStatus 状态、MQCount 次数。结构与 business_task 同构，当前投递管道停用（BR-JPW-54）。

### activity（活动表，jpos 库）
> ActivityMapper.xml:40-69、503-513。

| 字段 | 含义 |
|------|------|
| status | 活动状态（进行中 ONGOING=1 / 已结束 FINISHED，外部 DTO ActivityStatus） |
| end_date | 结束时间 |
| activity_type | 1=有 7 天宽限 / 2=无宽限（超期判定差异，BR-JPW-50） |
| target_type | 停止条件（仅为空才自动停止，BR-JPW-48） |
| threshold_number | 阈值（预警/临近判定） |
| near_type | 临近阈值状态（0 未临近 / 1 临近，BR-JPW-45） |
| jing_bean_Id | 关联豆池 |
| first_biz_category_id | 一级类目（POP 过滤/豁免依据） |
| erp_id | 申请人 |

### activity_threshold_warning（阈值报警台账，jpos 库）
> ActivityThresholdWarning.xml:8-17。

| 字段 | 含义 |
|------|------|
| activity_id | 活动标识 |
| status | 报警状态（0 不报警 / 1 报警，三段式刷新，BR-JPW-40） |
| times | 报警次数 |
| end_date | 结束时间 |
| created / modified | 创建/修改时间 |

### 其他表（jpos 库，标准 CRUD 无独立业务规则）
- activity_concern_person（活动关注人：邮箱/ERP）
- activity_rule（活动规则：规则状态，到期停止时随活动一起置 FINISHED，BR-JPW-49）

## 状态机

### 豆池扣减任务状态机（business_task.BusinessStatus；Constants.java:42-56）
```
0 未完成 ──加锁(乐观锁,需pin匹配)──▶ 1 锁定 ──扣减成功──▶ 2 成功 ──清理任务──▶ (物理删除)
   ▲                                  │
   │                                  └─扣减失败(回退,次数+1,退避businessCount×3分钟)─▶ 0 未完成
   │                                  │
   └──锁定超时(>10分钟)解锁任务重置───◀┘ 1 锁定
```
- 状态值：0=未完成(UNFINISHED)、1=锁定(LOCK)、2=成功(SUCCESS)、**3=失败(FAILED) 已定义但本流程未使用**。
- **关键**：扣减失败回到 0 重试（非进入 3），failStatus=TASK_STATUS_UNFINISHED（BusinessTaskDaoImpl.java:90 已核实）。
- **终态**：仅 2 成功（随后被物理删除）。**无"永久失败"终态、无重试次数上限熔断**，理论上失败任务无限重试，businessCount 仅用于退避（每多一次 +3 分钟延后被拾取）。

### 用户明细 MQ 任务状态机（task.MQStatus；当前停用）
- 同构：0 未完成→1 锁定→2 成功（成功后删除）；失败回退。

### 活动状态（com.jd.jpos.rpc.dto.ActivityStatus，外部 DTO）
- 进行中 ONGOING（值=1）作为各扫描入口过滤条件；FINISHED 作为到期停止终态（AutoStopActivityService.java:63-64）。

### 活动阈值报警状态（EActivityWarnStatus.java:9-18）
```
执行前：全表重置为不报警(0)
执行中：命中条件置报警(1) 且 times+1
执行后：清理仍为不报警(0) 的记录
```
- 0 不报警 / 1 报警（三段式，BR-JPW-40）。

### 报警原因枚举（ActivityAlarmLogReason.java）
- 1 = 低于设置余额（策略1，余额≤用户阈值）
- 2 = 低于安全天数（策略2，估算可用天数≤安全天数）

### 临近阈值状态（activity.near_type；WarningActivityService.java:366-376）
- 0 未临近 / 1 临近；仅状态变化时才落库。

## 缓存键模型（JIMDB，两套集群）

| 缓存 | 有效期 | 用途 | file:line |
|------|--------|------|-----------|
| 分布式调度锁（前缀+bean名，值=本机IP） | 60 秒（可配 cacheAbstractScheduleTime） | 单机执行抢锁 | AbstractSchedule.java:65-73；Constants.java:106-107 |
| poolManage 标志 | 5 小时（18000 秒） | 扣减门控 | Constants.java:101-102；JimdbServiceImpl.java:46-51 |
| 豆池余额缓存 | 永久（比对覆盖写入）/ 活动任务取数缓存 60 秒 | 余额读取与比对 | PoolCompareListener.java:125；RedisObjectType.java:15 |
| 负豆池标记 | 10 分钟 | 比对期间跳过该豆池 | PoolCompareListener.java:116-119 |
| 报警频控 | 30 分钟 | 同池报警去重 | DuccConfig.java:33-34 |
| 咚咚 token | 15 分钟 | 推送鉴权 | RedisObjectType.java:19 |
