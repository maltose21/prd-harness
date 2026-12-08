# jingbean-data-work 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：arch-analysis §7 + spring-mq-consumer.xml + application-dev.properties + 监听器源码确认。

## 订阅的 MQ（消费侧）

本仓是纯 MQ 消费 worker，订阅三类消息（两个监听器，日维度监听器内部按部署配置分双源）：

| 主题(topic) | 监听器 | 消息形态 | 触发时机 | 部署条件 | 来源 |
|------------|--------|---------|---------|---------|------|
| `mJingbean_sysmess` | IncomeExpendMqListener | JSON 文本 | 主站京豆每笔交易流水产生 | 部署 type=1（主站京豆） | spring-mq-consumer.xml:14-17 + application-dev.properties:19,22 + IncomeExpendMqListener.java:85-90 |
| `mJingbean_sysmess` | IncomeExpendMqListener | 数据库变更日志(binlake/DRC) | 商业化积分台账库交易流水变更 | 部署 type=2（商业化积分） | IncomeExpendMqListener.java:91-160 + IncomeExpendHandlerMessageTypeEn.java:11 |
| `mJingbean_sysmess2` | UserMontStatDrcMqMessageListener | 数据库变更日志(binlake/DRC) | 月收支统计表行变更 | 始终订阅 | spring-mq-consumer.xml:19-22 + application-dev.properties:20 |

> 关键：日维度双源（主站 JSON / 商业化 binlog）**共用同一主题** `mJingbean_sysmess`，由部署级配置 `incomeExpend.handlerMessage.type`（1/2）切换处理逻辑，**同实例只处理一种源**（存在两套部署）。非两个主题、非单实例同时处理。[arch-analysis §9 对 seed 的修正①]

## 消费幂等与并发控制（消费副作用约束）

| 机制 | 键 | TTL | 行为 | 来源 |
|------|----|----|------|------|
| 日维度消息去重 | 消息业务号 | 48h（兜底） | SETNX 抢占成功才处理；失败=重复消费，记录错误并跳过；正常流程 finally 即删键 | JimdbKeyEn.java:18 + IncomeExpendMqListener.java:177-201 |
| 日维度用户级互斥锁 | 账户号 + pin | 40s | SETNX 抢占；失败=并发，删去重键后抛异常（可重投重试） | JimdbKeyEn.java:22 + IncomeExpendMqListener.java:182-188 |
| 月维度 | 无 | — | 无去重、无互斥锁，逐行直接落账，依赖台账侧幂等键去重 | UserMontStatDrcMqMessageListener.java:62-94 |

## 失败重投语义

- 日维度：业务处理异常时**先删去重键与锁键再抛出**（避免未删 key 即重试被自身去重误拦），异常上抛触发 JMQ 重投。[IncomeExpendMqListener.java:192-201]
- 台账返回非成功(0000)/非重复(0004)码 → 抛异常 → JMQ 重投。[IncomeExpendServiceImpl.java:47-51；ReRunIncomeExpendMonthServiceImpl.java:30-34]

## 不发 MQ（生产侧）

- **本服务不生产任何 MQ**。MQ 生产者配置文件存在但无任何 bean。[spring-mq-producer.xml 无 bean]
- 注释中曾有 producer 地址/topic（transAdminJingbeanResultTest）但全部注释禁用。[application-dev.properties:10-14]
- 落库副作用通过 JSF 直调台账系统完成（见 api.md 出站接口），不经 MQ 同步。
