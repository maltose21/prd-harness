# jingbean.dataBack.worker events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- SendMQSchedule/SendMQUnLockSchedule 调度发送与解锁。

## 发送/后续触发

- SendMQSchedule 发送 MQ；DellSuccDataSchedule 清理成功数据。
