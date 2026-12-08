# point-shop-sep events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- ExportApiController 接收外部通兑 HTTP/API 请求。

## 发送/后续触发

- ScoreExchangeProviderServiceImpl.exchangeOperateAsync 异步处理兑换操作。
## [TRD-批次1-point-shop-sep]

- TRD-2025-Q3-7：`ScoreExchangeProviderServiceImpl.exchangeOperateAsync`触发异步通兑处理，查询侧需支持处理中结果。
- TRD-2025-Q3-7：`ScoreExchangeProviderServiceImpl.queryScoreExchangeList`用于订单日志/兑换记录分页查询。
- TRD-2025-Q4-积分商城异业迁移：外部积分供应商适配失败会抛BusinessException，需要调用方记录失败原因。
- TRD-2026-H2-3：汪贝/古井贡酒新架构迁移需要在切流前配置店铺库存模式、兑换转发规则、白名单和黑名单。
- TRD-2026-H1-1：京豆通结算写XML把`jingbeanCostDetail`和`promoCostDetail`按节点写入结算结构。
- TRD-2026-H2-15：手机号模式查询/透传事件需避免在日志、消息和回调中输出明文手机号。
