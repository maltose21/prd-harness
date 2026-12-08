# bean-deduction-rule system_facts

> P2 已从 `~/jd-repos/bean-deduction-rule` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `finance`
- source_path: `~/jd-repos/bean-deduction-rule`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`
## [TRD-批次3-bean-deduction-rule]

- TRD-批次3覆盖J域抵扣规则：送礼京豆、店铺维度屏蔽、小额灵活抵扣、2026抵扣SDK店铺屏蔽设计。
- TRD-批次3来源分层：2026抵扣SDK店铺屏蔽直接采用；2025送礼/店铺/小额事实已按当前源码锚点或无锚点模型描述分层。
- TRD-批次3核心边界：本仓负责抵扣规则SDK计算、试算、SKU/费用分摊、商家/店铺/类目等屏蔽配置与管理端维护。
- TRD-批次3兼容说明：2025送礼文档中的`calculationMode`字段未在当前源码定位，相关互斥规则仅列入报告待复核，不写成已验证源码事实。
- TRD-批次3使用提醒：J域需求全部归本仓，涉及jingbean-core的4合1接口只作为调用方/承接方边界，不替代本仓规则事实。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [bean-deduction-rule-R001] | 到手价试算按一单一品一件预估，复杂购物车不能直接套单品结果 | business-rules.md#业务规则要点 | BeanDeductionRuleCommonService.deductionRulePreCalc | 2026-11-02 |
| [bean-deduction-rule-R002] | 京豆抵扣金额会按费用项分摊，结算需求需写清费项口径 | business-rules.md#业务规则要点 | BeanDeductionRuleCommonService.beanFeesSplit | 2026-11-02 |
| [bean-deduction-rule-R003] | 费用分摊按不同费类型拆分，退款/对账必须保留拆分明细 | business-rules.md#业务规则要点 | BeanDeductionRuleCommonService.allocateBeanAmountToFeeTypes | 2026-11-02 |
| [bean-deduction-rule-R004] | 用户余额不足启用豆量时整体不可用，前端展示要区分规则不可用和余额不足 | business-rules.md#业务规则要点 | BeanDeductionRuleShopService.checkUserBeanBalanceInfos | 2026-11-02 |
| [bean-deduction-rule-R005] | 公司专属豆也会参与启用豆量校验，企业/专属豆需求需单列 | business-rules.md#业务规则要点 | BeanDeductionRuleShopService.checkCompanyBeanBalanceInfos | 2026-11-02 |
| [bean-deduction-rule-R006] | 全球购商品可用豆需调用 OCS 校验，跨境场景不能只看本地规则 | business-rules.md#业务规则要点 | BeanDeductionRuleService.calOverSea | 2026-11-02 |
| [bean-deduction-rule-R007] | 抵扣规则计算统一入口按站点分发到主站、京喜/云站点或B商场逻辑，送礼/小额/店铺屏蔽PRD都应先明确站点和渠道 | business-rules.md#TRD-批次3-bean-deduction-rule | BeanDeductionRuleCommonService.deductionRuleCalc | 2026-09-06 |
| [bean-deduction-rule-R008] | 主站抵扣正式计算会读取SKU、用户和规则结果，J域需求不能只给订单总金额，必须保留SKU粒度输入 | business-rules.md#TRD-批次3-bean-deduction-rule | BeanDeductionRuleService.deductionRuleCalc | 2026-09-06 |
| [bean-deduction-rule-R009] | 全球购通过独立分支处理isOverseaPurchase，送礼最小用豆模式与全球购互斥的旧TRD说法需在产品规则中单列验收 | business-rules.md#TRD-批次3-bean-deduction-rule | BeanDeductionRuleService.calOverSea | 2026-09-06 |
| [bean-deduction-rule-R010] | 商家/店铺屏蔽配置保存时会校验入参、判断有效记录并同步维护规则表达式，不能只改管理页面不更新规则表达式 | business-rules.md#TRD-批次3-bean-deduction-rule | VenderIdsController.save | 2026-09-06 |
| [bean-deduction-rule-R011] | SKU命中类目/商家等屏蔽时会返回不可用原因，2026店铺屏蔽扩展需补齐店铺维度不可用提示 | business-rules.md#TRD-批次3-bean-deduction-rule | RuleRunnerCommonServiceV1.deductionFilterErrMsg | 2026-09-06 |
| [bean-deduction-rule-R012] | 到手价试算需要同步使用“类目+商家+店铺”屏蔽规则，否则试算可用与正式抵扣会不一致 | business-rules.md#TRD-批次3-bean-deduction-rule | BeanDeductionRuleService.deductionRulePreCalc | 2026-09-06 |
| [bean-deduction-rule-R013] | 抵扣平台类目/组套规则保存时会做参数校验、查询已有类目并在事务内更新或新增 | business-rules.md#TRD-批次6-bean-deduction-rule | CategorysController.save | 2026-09-06 |
| [bean-deduction-rule-R014] | TRD-2025-Q3-22包销3.0要求抵扣平台提供SDK给结算，根据规则表达式识别组套并执行 | business-rules.md#TRD-批次6-bean-deduction-rule | [无代码锚点,业务规则] | 2026-09-06 |
| [bean-deduction-rule-R015] | TRD-2025-Q3-22包销3.0数据示例使用bean_deduction_rule_exp | business-rules.md#TRD-批次6-bean-deduction-rule | [无代码锚点,业务规则] | 2026-09-06 |
| [bean-deduction-rule-R016] | 后台维护商品标识黑名单（站点+渠道+标记维度），与规则表达式联动 | business-rules.md#商品标识黑名单-代码真相 | WaresFlagBlacklistManagerImpl.addWaresFlagBlacklist | 2026-11-02 |
| [bean-deduction-rule-R017] | 抵扣规则表达式仅限变量比较/逻辑运算，危险方法调用被引擎黑名单拦截 | business-rules.md#代码同步2026-11-bean-deduction-rule | QlExpressUtil.execute | 2026-11-02 |
| [E001] | DeductionTypeEnums抵扣类型 | data-model.md#状态枚举 | DeductionTypeEnums | 2026-11-02 |
| [E002] | DeductionFilterEnums过滤原因 | data-model.md#状态枚举 | DeductionFilterEnums | 2026-11-02 |
| [E003] | YnEnums启停开关 | data-model.md#状态枚举 | YnEnums | 2026-11-02 |
| [E004] | ExpressionRuleTypeEnums表达式规则类型 | data-model.md#状态枚举 | ExpressionRuleTypeEnums | 2026-11-02 |
