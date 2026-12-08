# jingbean.dataBack.worker 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：分析 §7（跨系统调用）+ §3b（死代码纠偏）。

## 活线：无 MQ 事件，仅 UMP 业务告警

**本仓活代码不发任何 MQ 事件。** 迁移过程的对外信号全部通过 UMP businessAlarm（非消息队列）：

| 信号 | 触发时机 | 通道 / alarm key | 来源 |
|------|---------|-----------------|------|
| 迁移完成告警 | 某实例表区间全部迁完（stopMoveDataIds 清空）→ "X 之前数据迁移完毕"，含服务名/表区间/截止时间 | UMP businessAlarm `jingbean.backData.worker.common.alarm` | BR-DBW-018；execute :93-98 |
| 删除失败告警 | 校验通过但删在线返回 0 行 | UMP businessAlarm `jingbean.backData.worker.common.alarm` | BR-DBW-010；deleteTransDetail :193-197 |
| 写历史异常告警 | 批量插历史库非主键冲突异常 | UMP businessAlarm `jingbean.backData.worker.commonAlarm` | BR-DBW-012；backOneTab :139-143 |

> 这些是**监控告警**（运维侧），不是业务消息队列契约，无 topic/消费方语义。

## 死/遗留：未激活的 MQ（不构成本仓契约）

> ⚠️ 以下 MQ 相关类存在于源码，但**无任何 Spring bean 装配、producer 恒为 null**，属从兄弟"余额 worker"模板带来的遗留死代码。**不应据本仓登记其下游契约**；如需登记应以真正的生产者仓为准。[分析 §3b, §7, §10]

| 遗留 MQ | 设计意图（死代码） | 死因证据 | 来源 |
|---------|------------------|---------|------|
| JMQ topic `Jingbean_sysmess` | 任务处理结果消息（业务键=任务 id，超时 5000ms） | 全仓无 producer bean，`TaskSendMQServiceImpl.producer` 恒为 null | BR-DBW-024；TaskSendMQServiceImpl.java:25,62-63 |

## 关联知识

- 业务规则（含 BR-DBW-018 完成告警 / BR-DBW-024 遗留 MQ）→ business-rules.md
- 跨系统调用全景 → api.md
- 死代码全貌 → common-risks.md
