# jd-sep data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- ExchangeWareResponse/ActivityWareResponse：兑换商品与活动商品。
- ExchangeQueryListResponse/ExchangeQueryDetailResponse：兑换订单列表和详情。
- CancelExchangeResponse：取消兑换结果。

## 状态/枚举

- [E001]Order：兑换订单状态 (last_verified:2026-11-02)。
- [E002]MixPayRollbackEnum：混合支付回滚状态 (last_verified:2026-11-02)。
- [E003]ResponseCodeEnum/[E004]RequestResultEnum：请求结果 (last_verified:2026-11-02)。
## [TRD-批次1-jd-sep]

- `se_activity_ware.promo_cost_detail`:活动商品促销成本分摊记录，批量提报落库并同步缓存（来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityWareMapper）。
- `se_activity_ware.jingbean_cost_detail`:活动商品京豆成本分摊记录，供新架构下单透传和结算写XML（来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityWareMapper）。
- `se_business.enable_daily_exchange_time`:租户是否开启每日兑换时间段开关（来源:TRD-2026-H1-1-京豆商城设计,代码已验证BusinessMapper）。
- `se_activity.daily_exchange_time_slots`:活动每日可兑时间段JSON，shop端创建/编辑活动时维护（来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityMapper）。
- `taskData.rollbackType`:sepsoa取消兑换任务持久化回滚类型，供异步handler和mall透传读取（来源:TRD-2026-H1-5-取消兑换回滚标识）。
- `se_ware_custom.ext_param.plusCooperatorSkuType`:plus异业商品模式，存量7需刷成1以支持手机号-手机号模式（来源:TRD-2026-H2-15-异业手机号模式）。
- `sep-es/se_activity_ware`:活动商品ES索引需随plusCooperatorSkuType刷数同步更新（来源:TRD-2026-H2-15-异业手机号模式）。

## [TRD-批次5-jd-sep]

- TRD-2025-Q1-10洗豆请求至少需要pin、businessId、来源积分类型、兑换数量和业务流水号，缺少这些字段无法定位兑换/回滚责任方。
- TRD-2026-H2-14 se_customer唯一性由`business_type + user_pin`表达，同一业务身份同一用户重复插入应视为幂等场景处理。
- TRD-2025-Q1-10挽单验资依赖用户积分余额、扣减积分值和业务身份字段，PRD新增字段时需说明是否参与验资计算。
