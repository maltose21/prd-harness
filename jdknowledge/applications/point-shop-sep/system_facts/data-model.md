# point-shop-sep data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- ScoreExpireDetail：积分过期明细。
- ScoreSupplierEnum/SupplierEnum：供应商。
- ScoreOperateTypeEnum：积分操作类型。

## 状态/枚举

- [E001]ResultCodeEnum/[E002]BusinessResultCode：业务返回码 (last_verified:2026-11-02)。
- [E003]ScoreOperateTypeEnum：1-扣减、2-增加等操作类型 (last_verified:2026-11-02)。
## [TRD-批次1-point-shop-sep]

- `ScorePointsParam.rollbackSecondBusinessId`:积分回滚第二业务单号，支撑跨系统回滚追踪（来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScorePointsParam）。
- `ScoreExchangeQueryParamDto`:兑换记录分页查询入参，支撑新架构订单日志查询（来源:TRD-2025-Q3-7-新架构订单日志查询接口文档,代码已验证ScoreExchangeProviderServiceImpl.queryScoreExchangeList）。
- `ScoreExchangeDto`:通兑兑换记录返回对象，PRD需说明展示字段和状态口径（来源:TRD-2025-Q3-7-新架构订单日志查询接口文档,代码已验证ScoreExchangeProviderServiceImpl）。
- `ScoreChannel`:积分渠道对象，承载通兑平台渠道归属（来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScoreChannelServiceImpl）。
- `ExchangeMonthBill`:通兑月账单对象，涉及结算/对账时需说明统计周期和金额口径（来源:TRD-2026-H1-1-京豆通结算xml,代码已验证ExchangeMonthBill）。
- `ScoreOperateTypeEnum`:积分操作方向枚举，回滚时需区分扣减和增加（来源:TRD-2025-Q4-更新库存幂等问题修复,代码已验证ScoreOperateRpcServiceImpl.rollBackScore）。
- `ScoreBasicsInfoParam`:外部积分基础信息参数，供应商适配时需明确pointsType、site、tenantId、businessGroup（来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证PointsBeanFactory）。
