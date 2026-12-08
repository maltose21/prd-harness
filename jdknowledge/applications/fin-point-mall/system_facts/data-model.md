# fin-point-mall data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- ExchangeOrderLogResponse：兑换订单日志。
- ExchangeRestrictionDTO：兑换限制。
- ActivityWareExtInfoEnum：活动商品扩展信息。
- DeviceInfoDTO：设备信息。

## 状态/枚举

- [E001]CancelStepType/[E002]StepType/[E003]SagaTxEnum：取消步骤和事务步骤 (last_verified:2026-11-02)。
- [E004]JdPayTradeStatus：京东支付交易状态 (last_verified:2026-11-02)。
- [E005]StockLimitTypeEnum：库存限制类型 (last_verified:2026-11-02)。
## [TRD-批次1-fin-point-mall]

- `promo_cost_detail`:活动商品促销成本分摊记录，京豆商城提报后供下单透传通下（来源:TRD-2026-H1-1-京豆商城设计）。
- `jingbean_cost_detail`:活动商品京豆成本分摊记录，需同步到活动商品缓存并在兑换提单时读取（来源:TRD-2026-H1-1-京豆商城设计）。
- `enable_daily_exchange_time`:租户/活动每日兑换时间段开关，0关闭、1开启（来源:TRD-2026-H1-1-京豆商城设计）。
- `daily_exchange_time_slots`:每日可兑时间段JSON列表，兑换时用于当天时段校验（来源:TRD-2026-H1-1-京豆商城设计）。
- `rollbackType`:取消兑换回滚类型，0默认回收权益且退积分，1仅退积分不回收权益（来源:TRD-2026-H1-5-取消兑换回滚标识）。
- `fin_exchange_order_logistics.user_phone_encrypt`:plus异业手机号-手机号模式订单物流表加密手机号字段（来源:TRD-2026-H2-15-异业手机号模式）。
- `address_detail_encrypt`:兑换单物流地址密文字段，治理要求明文字段下线且不同时保留明文密文双态（来源:TRD-2026-H2-7-地址加密）。
