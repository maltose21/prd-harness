# jposMiddleware 事件契约（events / MQ）

> 单应用 MQ/事件事实层（域：sep / 对外 SOA 中间件门面）。来源：arch-analysis §7 + spring-config-jsf.xml + 源码扫描。

## 无 MQ 事件（纯同步门面）

jposMiddleware **不生产、不消费任何 MQ 消息**。它是对外积分操作的同步 SOA 中间件门面：所有能力均为请求→同步委托下游台账→同步返回。代码扫描确认无 JMQ Producer/Consumer、无 `@JmqListener`/`MessageListener`、无定时 Job/Worker/Task 类（spring-config-service.xml / spring-config-jsf.xml 中 `consumer` 均为 JSF RPC 消费方，非 MQ 消费）。

证据：
- 仓内无 MQ 生产/消费类（grep `MessageProducer`/`JmqProducer`/`@JmqListener`/`MessageListener`/`producer.send` 命中 0；spring 配置无 jmq topic 定义）。
- 无 `*Job.java`/`*Worker.java`/`*Task.java`（业务定时任务）。
- 所有跨系统交互均为 **JSF 同步调用**（spring-config-jsf.xml provider/consumer 均为 JSF RPC），见 api.md「跨系统接口」。

## 相关 MQ 落点在下游（非本仓）

本仓委托下游台账后，**台账侧（marketingbeans）**可能触发的 MQ（财务台账同步、豆池比对、即将过期提醒、退豆风控监控等）均**不在本仓发送**，落点与契约见 `applications/marketingbeans/knowledge/events.md`。本仓只负责同步委托，不感知台账侧的异步事件。

## 异步语义（非 MQ）

本仓仅有的"异步/降级"语义均为同步路径内的开关行为，不涉及 MQ：
- 风控接口调用异常时吞异常按通过处理（同步降级，非 MQ）。[BR-JPOS-009]
- 预估过期豆查询降级（开关 expireIsStop 开启直接返回 0，同步降级）。[BR-JPOS-056]
- 豆池规则两级缓存（本地 Guava + Redis），变更时主动删 Redis 缓存（缓存操作，非 MQ）。[BR-JPOS-057]
