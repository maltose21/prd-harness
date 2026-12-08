# bean-deduction-rule business-rules

> 每条规则锚点均来自 `~/jd-repos/bean-deduction-rule` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [bean-deduction-rule-R001] `BeanDeductionRuleCommonService.deductionRulePreCalc`：到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果(last_verified:2026-11-02)。
- [bean-deduction-rule-R002] `BeanDeductionRuleCommonService.beanFeesSplit`：京豆抵扣金额会按费用项分摊，结算需求需写清费项口径(last_verified:2026-11-02)。
- [bean-deduction-rule-R003] `BeanDeductionRuleCommonService.allocateBeanAmountToFeeTypes`：费用分摊按不同费类型拆分，退款/对账必须保留拆分明细(last_verified:2026-11-02)。
- [bean-deduction-rule-R004] `BeanDeductionRuleShopService.checkUserBeanBalanceInfos`：用户余额不足启用豆量时整体不可用，前端展示要区分规则不可用和余额不足(last_verified:2026-11-02)。
- [bean-deduction-rule-R005] `BeanDeductionRuleShopService.checkCompanyBeanBalanceInfos`：公司专属豆也会参与启用豆量校验，企业/专属豆需求需单列(last_verified:2026-11-02)。
- [bean-deduction-rule-R006] `BeanDeductionRuleService.calOverSea`：全球购商品可用豆需调用 OCS 校验，跨境场景不能只看本地规则(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
## [TRD-批次3-bean-deduction-rule]

- [bean-deduction-rule-R007] `BeanDeductionRuleCommonService.deductionRuleCalc`：抵扣规则计算统一入口按站点分发到主站、京喜/云站点或B商场逻辑，送礼/小额/店铺屏蔽PRD都应先明确站点和渠道(来源:TRD-2025-Q1-07-送礼京豆接口,代码已验证BeanDeductionRuleCommonService.deductionRuleCalc,last_verified:2026-09-06)。
- [bean-deduction-rule-R008] `BeanDeductionRuleService.deductionRuleCalc`：主站抵扣正式计算会读取SKU、用户和规则结果，J域需求不能只给订单总金额，必须保留SKU粒度输入(来源:TRD-2025-Q1-07-送礼京豆接口,代码已验证BeanDeductionRuleService.deductionRuleCalc,last_verified:2026-09-06)。
- [bean-deduction-rule-R009] `BeanDeductionRuleService.calOverSea`：全球购通过独立分支处理`isOverseaPurchase`，送礼最小用豆模式与全球购互斥的旧TRD说法需在产品规则中单列验收(来源:TRD-2025-Q1-07-送礼京豆接口,代码已验证BeanDeductionRuleService.calOverSea,last_verified:2026-09-06)。
- [bean-deduction-rule-R010] `VenderIdsController.save`：商家/店铺屏蔽配置保存时会校验入参、判断有效记录并同步维护规则表达式，不能只改管理页面不更新规则表达式(来源:TRD-2025-Q2-5-店铺维度抵扣屏蔽,代码已验证VenderIdsController.save,last_verified:2026-09-06)。
- [bean-deduction-rule-R011] `RuleRunnerCommonServiceV1.deductionFilterErrMsg`：SKU命中类目/商家等屏蔽时会返回不可用原因，2026店铺屏蔽扩展需补齐店铺维度不可用提示(来源:TRD-2026-H1-25-抵扣SDK店铺屏蔽,代码已验证RuleRunnerCommonServiceV1.deductionFilterErrMsg,last_verified:2026-09-06)。
- [bean-deduction-rule-R012] `BeanDeductionRuleService.deductionRulePreCalc`：到手价试算需要同步使用“类目+商家+店铺”屏蔽规则，否则试算可用与正式抵扣会不一致(来源:TRD-2026-H1-25-抵扣SDK店铺屏蔽,代码已验证BeanDeductionRuleService.deductionRulePreCalc,last_verified:2026-09-06)。

## [TRD-批次6-bean-deduction-rule]

- [bean-deduction-rule-R013] `CategorysController.save`：抵扣平台类目/组套规则保存时会做参数校验、查询已有类目并在事务内更新或新增；包销3.0配置化需求不能绕过平台规则保存链路直接改库(来源:TRD-2025-Q3-22-包销3.0设计,代码已验证CategorysController.save,last_verified:2026-09-06)。
- [bean-deduction-rule-R014] TRD-2025-Q3-22包销3.0要求抵扣平台提供SDK给结算，根据规则表达式识别组套并执行屏蔽逻辑；真自营、包销3.0与指数商品的抵扣屏蔽逻辑应走统一配置化规则(来源:TRD-2025-Q3-22-包销3.0新架构,业务描述未代码确认,last_verified:2026-09-06)。
- [bean-deduction-rule-R015] TRD-2025-Q3-22包销3.0数据示例使用`bean_deduction_rule_expression`保存`rule_name=包销3.0`、`rule_expression=tcsp==1&&bxsp==1`、优先级和结果JSON；新增组套类型需给出表达式、优先级和启停状态(来源:TRD-2025-Q3-22-包销3.0设计,业务描述未代码确认,last_verified:2026-09-06)。

## [商品标识黑名单-代码真相]

- [bean-deduction-rule-R016] `WaresFlagBlacklistManagerImpl.addWaresFlagBlacklist`：后台维护商品标识黑名单（站点+渠道+商品标记维度），新增/停用走站点渠道校验+事务内更新，与规则表达式联动（`ruleExpressionService`）；2023 用豆 SKU 黑名单需求已落地为该能力(last_verified:2026-11-02)。

## [代码同步2026-11-bean-deduction-rule]

- [bean-deduction-rule-R017] `QlExpressUtil.execute`：抵扣规则表达式只支持上下文变量比较与逻辑运算（如类目、商家、用户标记字段间的 ==/!=/>/</&&/||），表达式引擎已开启危险方法黑名单，调用 Java 方法、反射加载类、执行系统命令等会被直接拒绝执行；新增屏蔽/组套等规则维度的 PRD 只能给字段比较式表达式，不能引入方法调用或脚本能力(last_verified:2026-11-02)。
