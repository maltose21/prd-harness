# bean-deduction-rule data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- RuleDetail/UserRuleDetail：规则明细和用户规则。
- BeanDeductionRulePreCalcResponse/SkuDeductionResponse：试算和 SKU 维度结果。
- BeanFeesSplitResponse/RuleResultDetail：费用分摊结果。

## 状态/枚举

- [E001]DeductionTypeEnums：抵扣类型 (last_verified:2026-11-02)。
- [E002]DeductionFilterEnums：过滤原因 (last_verified:2026-11-02)。
- [E003]YnEnums：启停开关 (last_verified:2026-11-02)。
- [E004]ExpressionRuleTypeEnums：表达式规则类型 (last_verified:2026-11-02)。
## [TRD-批次3-bean-deduction-rule]

- `BeanDeductionRuleReq.extMap.calculationMode`：送礼TRD定义`1=所有SKU可用豆求和`、`2=取所有SKU最小可用豆`，当前源码未定位该字段，写PRD需标注待研发确认(来源:TRD-2025-Q1-07-送礼京豆接口)。
- `BeanDeductionRuleReq.extMap.isOverseaPurchase`：全球购标识已在当前源码中存在，旧TRD要求其与`calculationMode=2`互斥，需单独验收错误提示(来源:TRD-2025-Q1-07-送礼京豆接口,代码已验证BeanDeductionRuleReq)。
- `SkuInfo.properties.shopId`：2026店铺屏蔽要求商品属性map新增店铺ID，用于生成/命中`shopId==xxx`规则表达式(来源:TRD-2026-H1-25-抵扣SDK店铺屏蔽)。
- `bean_deduction_venderids.type`：2026设计要求在商家屏蔽表上新增`type`字段，枚举`VENDER_ID/SHOP_ID`且默认商家(来源:TRD-2026-H1-25-抵扣SDK店铺屏蔽)。
- `RuleDetail.actualEnableAmount`：小额灵活抵扣要求实物启用金额支持两位小数，当前规则域对象使用`BigDecimal`承载(来源:TRD-2025-Q3-15-小额灵活抵扣,代码已验证RuleDetail.actualEnableAmount)。
- `DeductionRuleResult.lowerEnableAmount`：抵扣计算出参会回传最低启用金额，前端解释“订单金额小于启用金额”时应使用该字段口径(来源:TRD-2025-Q1-07-送礼京豆自测,代码已验证DeductionRuleResult.lowerEnableAmount)。
