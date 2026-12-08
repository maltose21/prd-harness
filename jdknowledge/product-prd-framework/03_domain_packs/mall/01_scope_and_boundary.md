# 01 范围与边界

## 本域管什么

- 新架构积分商城兑换订单、用户可取消校验、混合支付取消判断、订单日志查询和活动商品限制同步；来源：`applications/fin-point-mall/system_facts/responsibilities.md`、`applications/fin-point-mall/system_facts/capabilities.md`。
- 通兑外部接口、外部积分兑换、兑换记录查询、用户积分余额/流水查询和积分回滚；来源：`applications/point-shop-sep/system_facts/responsibilities.md`、`applications/point-shop-sep/system_facts/capabilities.md`。
- 外部积分供应商适配、积分渠道/积分池管理和通兑平台对接；来源：`applications/point-shop-sep/system_facts/responsibilities.md`、`applications/point-shop-sep/system_facts/business-rules.md`。
- 积分发放、消费、消费回滚、收入回滚、按计划名回滚、渠道风控和积分变化统计；来源：`applications/point-shop-sep-score/system_facts/responsibilities.md`、`applications/point-shop-sep-score/system_facts/capabilities.md`。
- 兑换高峰下的限流、异步兑换、延迟订单和补偿查询；来源：`applications/fin-point-mall/system_facts/common-risks.md`、`applications/point-shop-sep/system_facts/common-risks.md`。

## 本域不管什么

- 不负责普通京豆核心余额和京豆账本规则；来源：`applications/fin-point-mall/system_facts/responsibilities.md`、`applications/point-shop-sep/system_facts/responsibilities.md`、`applications/point-shop-sep-score/system_facts/responsibilities.md`。
- 不负责老积分商城全量后台、老订单页面和老活动商品主链路；来源：`applications/fin-point-mall/system_facts/responsibilities.md`、`applications/point-shop-sep-score/system_facts/responsibilities.md`。
- 不直接维护外部会员积分供应商的余额权威，只通过适配层查询或操作；来源：`applications/point-shop-sep/system_facts/responsibilities.md`。
- 不负责兑换商品库存本体；取消链路会依赖库存能力，但库存规则需转商品/库存域；来源：`applications/point-shop-sep-score/system_facts/responsibilities.md`、`applications/fin-point-mall/system_facts/capabilities.md`。
- 不负责 C 端页面渲染；来源：`applications/point-shop-sep/system_facts/responsibilities.md`。

## 上下游边界

- 上游是老入口分流、用户端/商家端取消调用、兑鸥/外部接入方、运营/商城/外部调用方；来源：`applications/fin-point-mall/system_facts/capabilities.md`、`applications/point-shop-sep/system_facts/capabilities.md`、`applications/point-shop-sep-score/system_facts/capabilities.md`。
- 下游是积分账户/流水库、积分渠道风控、外部积分供应商、支付、库存、优惠券和订单日志；来源：`applications/fin-point-mall/system_facts/capabilities.md`、`applications/point-shop-sep/system_facts/capabilities.md`、`applications/point-shop-sep-score/system_facts/capabilities.md`。
- 京豆计价兑换与外部积分兑换要分开：京豆核心余额转 finance，非京豆积分账户和通兑适配留在 mall；来源：`applications/point-shop-sep/system_facts/responsibilities.md`、`applications/jingbean-core/system_facts/responsibilities.md`。
