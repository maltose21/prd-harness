# jingbean-data-work events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- IncomeExpendMqListener.onMessage 消费收支消息。
- UserMontStatDrcMqMessageListener.onMessage 消费用户月统计消息。

## 发送/后续触发

- 无明确外发业务消息，以写统计数据为主。

## [TRD-批次5-jingbean-data-work]

- TRD-2025-Q2-13发/扣接口调用方需要把系统标识随流水事件传给统计链路。
- TRD-其他-KSA`TransactionDetailTransform`是交易流水Topic，承载pin、businessId、amount、callerId、site和tenantId。
- TRD-其他-KSA`points_expire`是过期消息Topic，承载过期数量和预计过期时间，供统计与提醒联动。
