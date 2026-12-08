# fin-point-mall capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/fin-point-mall` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 新兑换订单取消与日志查询

- 业务说明：对新链路兑换订单进行可取消校验、混合支付取消判断和订单日志查询。
- upstream：
- jd-sep 分流入口
- 用户端/商家端取消调用
- downstream：
- point-shop-sep-score 积分操作
- 支付/库存/优惠券/日志存储

### C2. 活动和活动商品同步

- 业务说明：从老活动/活动商品同步兑换限制相关数据到新域。
- upstream：
- 同步任务/管理端
- downstream：
- jd-sep 老活动数据
- 新订单限制数据


## 能力地图候选

- capability_name：新积分商城兑换订单域
- primary_repo：`fin-point-mall`
- domain：`mall`
- source_facts：`applications/fin-point-mall/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md
## [TRD-批次1-fin-point-mall]

- TRD-2026-H1-1：承接京豆商城新架构兑换提单能力，读取活动商品缓存中的促销/京豆成本分摊记录并向通下透传。
- TRD-2026-H1-5：承接取消兑换JSF能力，支持默认回收权益+退积分和仅退积分两种回滚类型。
- TRD-2026-H1-20：承接京豆通兑换风控能力，对ERP、支付券、异业兑换接营销风控拦截。
- TRD-2026-H2-7：承接新积分商城兑换单物流地址高敏字段加密、历史刷数和明密文比对能力。
- TRD-2026-H2-15：承接plus异业手机号-手机号模式兑换，校验手机号、存储加密手机号并向权益发放透传。
- TRD-2026-H2-3：承接汪贝/古井贡酒店铺迁移新架构后的余额查询、积分扣减和扣减回滚接口适配。
- TRD-2025-Q3-17：承接ERP订单库存验资能力，通过区域库存状态接口在兑换前判断是否可兑（代码已验证AreaStockGatewayImpl.queryAreaStockStateGlobal）。

## [代码同步2026-12-08-fin-point-mall]

- [fin-point-mall-R033] `ExchangeOrderRecoveryApiImpl.findStuckSagaTransactions`：新增异常兑换单恢复服务：支持积压 Saga 游标分页查询，以及单事务、指定库、动态分库、全库四种恢复入口。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/api/impl/ExchangeOrderRecoveryApiImpl.java:47#ExchangeOrderRecoveryApiImpl.findStuckSagaTransactions,last_verified:2026-12-08)。
