# newsoa.jpos 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：docs/training/arch-analysis/08-newsoa_jpos.md §5 状态机/枚举 + §8 数据模型 + 源码核对。
> 本仓持有的是"任务编排表 + 运营统计/台账副本 + 提醒任务/日志"；京豆余额/交易明细真相在 marketingbeans，不在此。

## 核心表（任务编排链）

| 表/对象 | 作用 | 关键字段 |
|---------|------|---------|
| MQ 任务表（订单/评价/退货分表） | 原始消息落库待规则匹配 | context（原始消息JSON）、status；查询对象 MqTaskQuery/MqTask |
| 京豆发放任务表 / 扣减任务表（订单/评价/定向/退货分表） | 过滤计算后待执行的发放/扣减任务 | 活动id、业务id(订单号)、pin、京豆数(jpeasNum)、UUID 构成要素(callerId/jpeasKey/jpeasBusinessId)、context、activityContext；实体 JpeasTask |
| 总台账任务表 | 待汇总的收支台账任务 | accountType(收/支)、accountSource(来源)、status；实体 JpeasAccountAllTask |
| 活动收支汇总表 | 活动累计收支，判超额停活动 | expendNumber(支出)、incomeNumber(收入)，与活动发放总量 issueTotal 比较；实体 ActivityAccountSumEntity |

## 分级台账表（HBase + DB 副本）

| 表/对象 | 维度 | 说明 |
|---------|------|------|
| 用户台账 AccountDetail | 用户维度 | HBase 三步分级第①步 |
| 兑换/活动台账 ExchangeJpeasDetail | 活动维度 | 第②步 |
| 订单台账 OrderAccountDetail | 订单维度 | 第③步；退货据此查原发放京豆数 |
| 用户日收支 HBase UserStatisticsDayHbase | 用户×日 | 财务明细日聚合 |
| 用户业务日 HBase UserBusinessDayHbase | 用户×业务×日 | 财务明细日聚合 |

## 提醒/推送/预警表

| 表/对象 | 作用 | 说明 |
|---------|------|------|
| 过期通知任务表（push/sms/ai） | 三渠道过期提醒任务 | 按 dbIndex+tableIndex 分库分表 |
| 消息推送日志表 MessagePushLog | 推送结果日志 | **200 张分表**；清理保留30天 |
| 动账推送表 PushMessage | 每日动账推送记录 | 同 pin 同日防重 |
| 收支预警表 BeanIncomeExpendWarn | 收支风控四类阈值预警 | 单笔收入/支出 + 多天累计收入/支出 |

## 状态机：HBase 台账任务（断点续做，BR-JOB-30）

```
UNHANDLED(未处理)
  → USER_ACCOUNT_FINISHED(用户台账完成)
  → ACTIVITY_ACCOUNT_FINISHED(活动台账完成)
  → ORDER_ACCOUNT_FINISHED(订单台账完成 → 删任务)
```
- 按状态位断点续做：中途失败保存进度，下次从断点续做。证据 JpeasHbaseAccountTaskServiceBase.java:122-173。
- 终态 = ORDER_ACCOUNT_FINISHED（删任务）。

## 状态机：过期提醒任务（BR-JOB-46）

```
STATUS_ENUM_WAITING(待处理)
  → STATUS_ENUM_DOING(处理中)
  → 成功删记录 / 失败还原待处理
```
- 守护任务将卡住的 DOING（超抽数间隔，默认60分钟）回置 WAITING。证据 StatusDaemonTaskServiceImpl.java:85-97。

## 枚举：消息推送日志状态（BR-JOB-33~37）

| 值 | 含义 | 处置 |
|----|------|------|
| SUCCESS | 推送成功 | 删记录 |
| FAILED | 推送失败（如配置错误） | 还原待处理，数据不删 |
| UNQUALIFIED | 不满足推送条件 | 删记录 |

证据：ExpireNoticePushTaskServiceImpl.java:280-311（MessagePushLogStatusEnums）。

## 枚举：活动状态（ActivityStatus）

| 值 | 含义 | 进入场景 |
|----|------|---------|
| ONGOING | 进行中 | 发放查 ONGOING |
| FINISHED | 已结束 | 退货查 ONGOING+FINISHED；定向完成置 FINISHED |
| STOPED | 已停止 | 超额停活动置 STOPED |

证据：JpeasRefundTaskServiceImpl.java:64-66；JpeasTargetTaskServiceImpl.java:208-209；JpeasAccountTaskServiceBase.java:489-490。

## 枚举：账务来源 EAccountSource

工作台账：订单 / 评价 / 定向 / 退货；接口台账：新增 / 扣减 / 强制扣减 / 兑换 / 回滚。证据 JpeasAccountAllJobImpl.java:149-176。

## 枚举：交易类型 JinbeanTradeType

| 值 | 含义 |
|----|------|
| EXPEND | 支出（发放） |
| INCCOME | 收入（扣减） |

证据 JpeasAccountTaskServiceBase.java:290, 425。

## 枚举：风控规则类型 EWarnRuleType（收支风控，BR-JOB-32）

单笔收入 / 单笔支出 / 多天累计收入 / 多天累计支出。证据 FinanceDetailMessageJobImpl.java:280-286。

## 枚举：定向活动类型 TargetType（BR-JOB-22）

| 值 | 含义 | 路由 |
|----|------|------|
| 0 | 发放 | 走发放 awardJpeas |
| 1 (DEDUCT) | 扣除 | 走扣减 deductJpeas |

证据 JpeasAccountTaskServiceBase.java:147-168。

## 枚举：发放单位 EIssueUnit（评价/晒单，BR-JOB-14）

| 值 | 含义 | 发放数 |
|----|------|--------|
| PIECE | 按件 | 直接发规则数 |
| TIMES | 按倍数 | 规则数 × 20（COMMENT_JPEAS_BASE，JpeasCommentTaskServiceImpl.java:23） |

## 与余额真相的边界

> 本仓**无独立京豆余额/批次模型**。营销豆批次（marketing_bean）、用户账户余额（UserAccounts）、分桶、有效期等模型归 marketingbeans/data-model.md。本仓发放/扣减只生成任务并触发财务 JSF，台账表是运营统计副本。
