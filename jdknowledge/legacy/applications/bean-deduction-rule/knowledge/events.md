# bean-deduction-rule 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：arch-analysis 全文 + 源码 grep 确认。

## 无 MQ 事件

本仓**不生产、不消费任何 MQ 事件**。已确认依据：
- 源码全量 grep（Producer / MessageListener / JmqListener / sendMessage / rocketmq / jmq / kafka）无命中。
- 各 pom.xml 无任何消息中间件依赖。
- 对外交互全部为**同步**形态：运营配置经 JSF 同步读写；结算系统经 client SDK 进程内同步调用；下游 jingbean 核心、OCS 经 JSF/RPC 同步调用；JimDB 缓存为同步读写 + 异步线程同步缓存（非 MQ）。

## 异步处理（非 MQ，定时任务 + 线程池）

虽无 MQ，本仓存在两处异步机制，列此备查：

| 异步机制 | 形态 | 触发/控制 | 来源 |
|---------|------|----------|------|
| 用户 pin 规则缓存同步 | 规则变更后异步写 JimDB Hash 缓存（线程，非 MQ） | 开关 pinKeySyncWriteJimSwitch=1 才同步写；缓存 key=siteId_channelId_pin | UserRuleDetailManagerImpl.java:328/339/390（BR-DED-36） |
| 用户 pin 缓存补偿 Job | 定时任务（约 10 分钟一次）分页扫规则下绑定 pin，按状态加/删缓存 | 开关 bindUserPinWriteCacheWorkSwitch（默认 1 开），分布式锁 8 分钟，多线程默认 2 | UserRulePinCacheWorkServiceImpl.java:54-265（BR-DED-37） |

> 上游京豆台账侧的 MQ（发放/消费/过期/回滚台账同步、退豆风控监控等）均不在本仓，落点在 jifen-soa / marketingbeans，见各自 events.md。本仓只在抵扣计算时实时读规则、算上下限、调 OCS 拆分，不参与京豆收支事件流。
