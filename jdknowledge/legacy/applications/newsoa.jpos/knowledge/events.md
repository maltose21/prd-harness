# newsoa.jpos 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：docs/training/arch-analysis/08-newsoa_jpos.md §7 跨系统调用 + 源码核对。
> 本仓核心交互模式是"MQ 落库 + 定时任务轮询"：上游消息先落任务表，再由 job 轮询消费（解耦削峰），而非 Listener 实时消费。

## 消费侧（上游 MQ → 本仓）

> ⚠️ 关键事实：MQ Listener 在 job 部署的 `spring-config-mq.xml`（:48-100）中**多被注释**。消息由共享的 web 端或独立消费方写入任务表，本仓 job 再轮询任务表。即"消费"语义在本仓多为"轮询任务表"，少数为活的 Listener。

| 消息 | 落点 | 消费方式 | 来源 |
|------|------|---------|------|
| 订单完成消息 | MQ 任务表（订单分表） | 落库后 job 轮询过滤 | spring-config-mq.xml:48-100 |
| 评价/晒单消息 | MQ 任务表（评价分表） | 落库后 job 轮询过滤 | 同上 |
| 退货消息 | MQ 任务表（退货分表） | 落库后 job 轮询过滤 | 同上 |
| 财务明细消息 | （本仓 FinanceDetailMessageJob 处理） | job 轮询，HBase 日聚合+风控 | FinanceDetailMessageJobImpl.java:73-416 |
| 总台账消息 | 总台账任务表 JpeasAccountAllTask | job 轮询汇总 | JpeasAccountAllJobImpl.java:92-275 |
| 回滚消息 | RollbackListener（MQ Listener） | **job 部署 mq.xml:87-90 listener 注释停用** | RollbackListener.java:39-66；mq listener 注释于 spring-config-mq.xml:87-90（另有平行定时任务 RollbackJpeasTaskJob 注释于 spring-config-job.xml:392-407，非同一符号） |
| 近7天过期营销豆提醒 | ExpireMarketingBeanNoticeListener→过期通知任务表 | **job 部署 mq.xml:98-100 listener 亦注释**；落库由 web/独立消费方完成，提醒 job 再轮询消费 | ExpireMarketingBeanNoticeListener.java:37-66；spring-config-mq.xml:98-100 |

## 生产侧（本仓 → 下游 JMQ）

| 生产者 | 消息 | 触发时机 | 来源 |
|--------|------|---------|------|
| pushMessageProducer | APP-Push 站内消息（京豆过期提醒） | 过期 Push 任务命中策略后推送 | ExpireNoticePushTaskServiceImpl.java:435；spring-config-mq.xml:43 |
| pushMessageProducer | APP-Push 站内消息（每日动账） | 前一天收支超阈值，12-20点推送 | PushMessageJobImpl.java:350 |

## 防重与去重机制（MQ/任务相关）

| 场景 | 机制 | 来源 |
|------|------|------|
| 总台账消息防重 | 按交易码 Redis 自增计数，>1 判重复并删记录 | JpeasAccountAllJobImpl.java:134-142 |
| 财务明细处理防重 | 按交易码 Redis 锁防重复处理，同 pin 串行；锁计数>20 强制释放防死锁 | FinanceDetailMessageJobImpl.java:121-130, 138-139 |
| MQ 防重表清理 | 只清 10 天前记录，分页 1000 批量删 | MessageAvoidRepeatTaskServiceImpl.java:22-32 |
| 过期推送周期防重 | 按推送周期防重（默认7天一次），防重 key 过期时间叠加随机抖动避免集中过期 | ExpireNoticePushTaskServiceImpl.java:293-303 |
| 动账推送防重 | 同 pin 同日防重（Redis）；消息有效期≥3天 | PushMessageJobImpl.java:294-298, 305-306 |

## 与京豆财务/台账真相侧的关系（边界）

- 发放/扣减/回滚的真实记账落账由本仓**同步 JSF 调用**京豆财务执行（见 api.md 跨系统接口），**不经 MQ 同步台账**。本仓写的是运营侧台账（总台账/HBase 分级台账），属统计副本。
- 营销豆"即将过期提醒"的源消息来自财务侧（经 ExpireMarketingBeanNoticeListener 落过期通知任务表；该 listener 在本仓 job 部署 mq.xml:98-100 注释，落库实由 web/独立消费方完成），本仓 job 只负责轮询任务表做提醒触达，不负责过期扣减落账（过期扣减在 marketingbeans，见 ../marketingbeans/）。
