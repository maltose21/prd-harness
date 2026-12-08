# bean-deduction-rule common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `BeanDeductionRuleService.buildCanNotUseResult`：不可用豆有专门结果，PRD 要展示具体不可用原因而非泛化失败。
- `BeanDeductionRuleService.calcUpperLimit`：上限计算是资损关键，新增抵扣口径必须校验上限。
- `BeanDeductionRuleCommonService.beanFeesSplit`：分摊结果影响退款和对账，不能只保留总抵扣额。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。
## [TRD-批次3-bean-deduction-rule]

- TRD-2025-Q1-07-送礼京豆接口：`calculationMode=2`与全球购`isOverseaPurchase=1`互斥，若未拦截会产生订单可用豆误算。
- TRD-2025-Q1-07-送礼京豆自测：部分SKU命中黑名单时订单可用豆可能为0，PRD需区分“规则不可用”和“余额不足”。
- TRD-2025-Q2-5-店铺维度抵扣屏蔽：店铺屏蔽配置若只改页面不改规则表达式，会导致管理端可见但SDK不生效。
- TRD-2026-H1-25-抵扣SDK店铺屏蔽：全部SKU命中店铺屏蔽时应返回`0032`，若只过滤部分SKU会造成用户可用豆展示误差。
- TRD-2025-Q3-15-小额灵活抵扣：实物启用金额支持两位小数后，金额单位和舍入规则必须明确，否则会造成分/元误差。
- TRD-2025-Q4-抵扣问题修复：抵扣问题修复涉及多应用联动，若只验SDK不验jingbean-core调用方会遗漏4合1接口兼容风险。
