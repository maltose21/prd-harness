# jbeanAccount events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- 工具 Action 驱动，无明确外部 MQ 消费。

## 发送/后续触发

- 无明确业务 MQ 发送，以数据库任务和账本调用为主。

## [TRD-批次5-jbeanAccount]

- TRD-其他-KSA`TransactionDetailTransform`承载交易流水事件，金额字段需同时保留amount和marketingAmount。
- TRD-其他-KSA`points_expire`承载过期消息事件，消费者必须按pin+accountNumber+expireTime定位用户过期金额。
- TRD-2025-Q2-13月度/日度统计消息应带domain，用于下游大数据表和看板归因。
