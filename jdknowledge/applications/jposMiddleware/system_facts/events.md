# jposMiddleware events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- 同步 RPC 调用为主，无明确业务 MQ 消费。

## 发送/后续触发

- 调用下游 jifen-soa/points-expire/bean-deduction-rule。

## [TRD-批次4-jposMiddleware]

- TRD-2025-Q2-32事件事实：NoCount上线顺序为SDK deploy、京豆对外服务分批发布、points-separate-biz-soa同步发布、购物返豆work日志治理。
- TRD-2025-Q3-12事件事实：流水隐藏上线属于展示口径发布事件，监控需覆盖隐藏前后查询成功率和异常日志。
- TRD-2025-Q3-余额汇总事件事实：queryUserBeanSummary接口异常分别记录JingBeanException和通用Exception，便于门面侧排障。
- TRD-2025-其他-PC前后端分离事件事实：PC前后端分离后余额、明细、过期积分和评论订单数均通过门面接口触发。
- TRD-2026-H1-6事件事实：登录态治理逾期按30/90/180天邮件和工单升级节奏推进。
