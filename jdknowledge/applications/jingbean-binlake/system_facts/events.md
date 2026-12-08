# jingbean-binlake events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- AbstractBeanBalanceMessageListener.onMessage 消费余额消息。
- JingbeanTradeRollbackMqMessageListener 消费交易回滚消息。
- JingbeanExpireBinlakeMqMessageListener 消费过期变更消息。

## 发送/后续触发

- 无明确对外业务消息；以更新缓存和内部转换为主。

## [TRD-批次5-jingbean-binlake]

- TRD-2025-Q2-7 PLUS过期通知事件链路为大数据计算、写入新表、binlake订阅、发MQ给PLUS监听。
- TRD-2025-Q3-21过期任务插入重复时应记录“任务已经存在，无需重复插入”，不应继续触发重试风暴。
- TRD-其他-010发豆/扣豆失败日志应独立写入指定category，供logbook或后续解析任务采集。
