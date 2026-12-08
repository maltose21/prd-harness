# jpos-board 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：docs/training/arch-analysis/14-jpos_board.md 第 6/7 节 + 抽样核对 FinanceDetailJmqListener / RealTimeDataServiceImpl 源码。

## 接收 MQ（消费方）

| MQ | 触发时机 | 入口 | 幂等/处理 | 来源 |
|----|---------|------|----------|------|
| 财务京豆交易明细 | 财务京豆系统产生京豆收发流水时近似每笔推送 | FinanceDetailJmqListener.onMessage → RealTimeDataServiceImpl.receiveFinanceDetail | 以"交易号"setNX 加锁 10 分钟 TTL，已处理交易号不再重复累加（防 JMQ 重投重复计数）[BR-BOARD-01] | FinanceDetailJmqListener.java:40-46 + RealTimeDataServiceImpl.java:45-50 |

- topic 由配置注入：`jpos.board.jmq.consumer.topic.financeDetail`（spring-jmq.xml）。
- 消费动作=纯统计累加（Redis incrBy），**无任何京豆账务事务**——本仓是财务流水的消费方，流水生产方属财务/income 域。
- 收支方向：amount>0 累加"支出/发豆"（取绝对值），amount≤0 累加"收入/回收豆"，按"全部"+"申请人 ERP"两维分别累计 [BR-BOARD-02/05]。

## 发送 MQ（生产方）

**本仓不作为 MQ 生产方**。看板的对外数据出口是：
- 对外 JSF 同步接口（addActivityAlarmLog / queryBoardActivityDayStat），见 api.md。
- HTTP 看板查询/导出（运营人员浏览器），见 api.md。

> 与发放/扣减/回滚类应用不同，看板不产生台账/比对/通知类 MQ；统计结果落自有库或 Redis，对外查询走同步调用。

## 定时任务（非 MQ，事件驱动的本仓调度）

> 看板的"周期性事件"由定时任务承载（spring-task.xml，cron 由配置注入），非 MQ。每个任务受独立 enable 开关控制，并以任务名 setNX 加 10 分钟锁保证集群单实例执行 [BR-BOARD-38]。

| 任务 | 作用 | 关联规则 |
|------|------|---------|
| activityCalcTask | 活动状态聚合（昨天/7天/15天/30天 4 窗口收支） | BR-BOARD-20/21/22/23 |
| activityMonitorTask | 活动监控（生效活动数/审批分布/临期预警，写 60 秒缓存） | BR-BOARD-14~19 |
| yearDataCalcTask | 年度京豆汇总（当年累计发豆/回收/UV，Redis 覆盖式） | BR-BOARD-40 |
| userDeptCalcTask | 活动申请人部门信息从 HR 同步（清表后全量落地） | BR-BOARD-37 |
| deletStatDataTaskTask | 历史统计/报警数据分批清理（保留天数可配，默认 365 天） | BR-BOARD-34/35 |
