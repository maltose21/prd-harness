# jbeanAccount 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：docs/training/arch-analysis/11-jbeanAccount.md §7 + mq.properties + spring-config-mq.xml。
> 本仓 MQ 链路较重：2 个消费者（统计/风控）+ 2 类生产（风控转发/过期推送）。

## 消费（作为消息消费方）

| MQ | Topic | 触发时机 | 处理 | 来源 |
|----|-------|---------|------|------|
| 月度收支统计 | JPOS 京豆交易消息 | 每笔京豆交易（消费 JPOS 交易系统） | 判重→剔营销豆→按符号分桶累加进缓存（只算普通豆） | JingBeanMonthMqListener.java:40 |
| 风控转发 | Jingbean_sysmess | 每笔京豆交易（消费 JPOS 交易系统） | 富化活动/类目/调用方元数据→按阈值转发风控 | RiskMqListener.java:31 + mq.properties:12 |

> 注：两个消费者在 spring-config-mq.xml:87-89 处被注释，**消费订阅由部署侧 JMQ 控制台配置**，监听器 Bean 由 component-scan 注册（applicationContext.xml）。

## 生产（作为消息生产方）

| MQ | Topic | 触发时机 | 去重/阈值 | 消费方 | 来源 |
|----|-------|---------|----------|--------|------|
| 风控流水转发 | risk_messages（riskTopic） | 富化活动元数据后 | **发送阈值**：交易额≥20(增收) 或 ≤-100(支出) 才发，区间内不发 | 风控系统 | MqServiceImpl.java:48-50 + mq.properties:15 |
| 过期京豆提醒 | 过期推送 Topic | 推送 Job 命中待过期用户、实时过期数>0 时 | 过期数≥1000/<1000 分档文案；### 占位替换为实际过期数 | 推送系统（用户） | ExpireJpeasPushImpl.java:235 + mq.xml:55 |

## 风控转发流水类型标注（BR-JBA-08）

- 增收 = INCOME(1)；支出 = CONSUME(2)。类型随 riskJingBean 一并发往 risk_messages。[MqServiceImpl.java:41,44 + TransactionEnum.java:5-6]

## 关联说明

- 风控转发的「先富化再发」「POP 调用方名解析」「发送阈值」详见 business-rules.md BR-JBA-05/06/07。
- 过期推送的「文案分档」「前置查实时过期数>0 才推」详见 business-rules.md BR-JBA-30/31。
- 本仓**不消费/生产**京豆发放、营销豆台账、退豆（reverseChargeback）相关 MQ —— 那些落点在 jifen-soa / marketingbeans。
