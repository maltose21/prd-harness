# point-shop-sep-score events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- SepScoreService/SepScoreOutService 接收积分操作调用。

## 发送/后续触发

- 积分变更后写流水并进入 ES/统计链路；部分场景通过 JMQ。
