# points-expire 事件契约（events / MQ）

> 单应用真实 MQ/事件事实层。来源：docs/training/arch-analysis/10-points_expire.md §7 + spring-config-mq.xml + 源码。

## 发出的 MQ

| MQ（生产者） | 触发时机 | 消费方 | 开关/重试 | 证据 |
|----|---------|--------|----------|------|
| APP Push 消息（expireProducer） | 过期前一个月 APP 推送任务执行时，按用户逐条发送过期提醒消息到 topic | 消息推送平台（APP Push 通道，本仓外） | retryTimes=3；受 imitatePushSwitch 模拟开关、白天时段、3天去重控制 | spring-config-mq.xml:12,18；ExpireBeansPushMessageServiceImpl.java:143,185 |

> APP 推送走 JMQ 异步；短信推送**不走 MQ**，直接 JSF 调用用户信息服务 sendTemplateMessage 同步发送（短信 JSF 报超时 JSF-22110 视为发送成功，避免重复发，UserInfoServiceImpl.java:84-96，见 BR-EXP-024）。

## 缓存 / 配置（非 MQ，但属事件/运行时契约）

| 类型 | 用途 | 关键约束 | 证据 |
|------|------|---------|------|
| JimDB（Redis） | 过期信息表缓存 | TTL 20 天；jimDBLowerSwitch 开则不走缓存直查库；无数据缓存空串防穿透 | JingBeanExpireBeansQueryServiceImpl.java:178-207；RedisPrefixEnums.java:17 |
| JimDB（Redis） | 推送去重锁 | APP/短信各用 SETNX+EXPIRE 去重；TTL = duringDays(3)×86400 + 随机(≤30分钟)防集中过期 | ExpireBeansPushMessageServiceImpl.java:264-272；DuccConfig.java:91-92 |
| DUCC（LafValue） | 运行时开关/阈值动态下发 | 详见 common-risks 配置开关清单 | DuccConfig.java |

## 不涉及的事件

- 本仓**不消费**业务 MQ（过期批处理由调度平台定时驱动，非消息驱动）。
- 本仓**不发**台账同步 MQ：真实扣豆经 JSF 同步调台账扩展服务（normalConsume），非 MQ 异步。
- 营销豆过期/即将过期提醒 MQ 落点在 marketingbeans（本仓仅在推送口径查询营销豆将过期量，见 BR-EXP-021）。
