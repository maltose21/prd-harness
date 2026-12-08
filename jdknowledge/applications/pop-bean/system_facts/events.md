# pop-bean events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- BeanRecoverMessageConsumer/BeanFeeMessageConsumer/BeanMessagePreConsumer 消费回收、费用和预处理消息。

## 发送/后续触发

- BeanSendMqDO/BeanSendMqVO 用于商家发豆消息。

## [TRD-批次4-pop-bean]

- TRD-2025-其他-pop切ducc事件事实：配置切换按预发验证、灰度单台、开关切DUCC、全量观察的顺序推进。
- TRD-2025-其他-pop大表治理事件事实：历史ES流水清理会发开始/完成告警，历史DB流水清理使用独立告警key。
- TRD-2025-其他-pop监控治理事件事实：发豆MQ首次失败后会重试，重试失败再触发余额回滚与业务告警。
- TRD-2026-H2-14事件事实：用户中心下线是外部依赖治理事件，POP侧需要记录被动改造与验证结果。
- TRD-批次4事件事实：POP核心链路的清理、发豆、回滚均为异步/运维事件，PRD不能承诺前台同步可见。
