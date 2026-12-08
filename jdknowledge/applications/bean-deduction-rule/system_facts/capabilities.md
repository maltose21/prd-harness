# bean-deduction-rule capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/bean-deduction-rule` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆抵扣规则试算与分摊

- 业务说明：按站点、渠道、用户、SKU 和费用项计算可用豆、到手价和分摊结果。
- upstream：
- 订单试算/结算调用方
- jingbean-core 抵扣门面
- downstream：
- OCS 商品校验
- 规则配置库
- 用户/公司豆余额

### C2. 抵扣规则后台维护

- 业务说明：保存和修改抵扣规则、用户规则、站点渠道配置。
- upstream：
- 运营后台用户
- downstream：
- 规则库/操作日志


## 能力地图候选

- capability_name：京豆抵扣规则配置与试算
- primary_repo：`bean-deduction-rule`
- domain：`finance`
- source_facts：`applications/bean-deduction-rule/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md
## [TRD-批次3-bean-deduction-rule]

- TRD-2025-Q1-07-送礼京豆接口补充抵扣计算模式能力：送礼场景需要在扩展参数中表达“整单可用豆取所有SKU最小值”。
- TRD-2025-Q2-5-店铺维度抵扣屏蔽补充屏蔽配置能力：管理端维护商家ID屏蔽并生成规则表达式，接口仍按查询类幂等处理。
- TRD-2025-Q3-15-小额灵活抵扣补充小额规则配置能力：站点/规则配置中的实物启用金额需支持两位小数，用于低门槛小额抵扣。
- TRD-2026-H1-25-抵扣SDK店铺屏蔽补充店铺维度屏蔽能力：平台页面同一套维护商家/店铺，SDK计算前注入`shopId`。
- TRD-2026-H1-25-抵扣SDK店铺屏蔽补充试算一致性能力：`deductionRuleCalc`和`deductionRulePreCalc`都要把屏蔽维度扩展为类目+商家+店铺。
- TRD-2025-Q1-07-送礼京豆自测补充结果解释能力：需要将商品不可抵扣原因、可用豆为0和订单启用金额不足区分展示。
