# points-expire events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- TransactionResourceController/PointsExpireQueryController 提供查询入口；任务调度驱动扣减。

## 发送/后续触发

- SmsController/NoticeController 支持短信和通知发送。

## [TRD-批次5-points-expire]

- TRD-2025-Q1-02过期扣减任务在线程池中处理多个pin，日志需保留每个pin的request用于追溯。
- TRD-2026-H1-16过期推送事件分APP、短信、AI外呼三类渠道，消息生成前先命中策略。
- TRD-其他-首航过期提醒通过`expireJpeasPushMessageV2`相关MQ配置发送过期提醒短信，`invalidDay=6`表示提前提醒窗口。
