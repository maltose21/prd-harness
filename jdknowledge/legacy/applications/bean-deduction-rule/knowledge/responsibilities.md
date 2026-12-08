# bean-deduction-rule 职责边界（京豆订单抵扣规则平台）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/05-bean_deduction_rule.md（codegraph + 源码逐行确认）。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/枚举），技术名仅供内部验证，PRD 输出不出现。

## 一句话定位

京豆订单抵扣规则平台：既是**规则配置管理后台**（运营经 JSF 配站点兑换比率、抵扣比例/类型、启用门槛、黑名单、用户专属规则），又是**嵌入结算系统的抵扣计算 SDK**（按站点+渠道加载规则表达式，跑黑名单屏蔽链与用豆规则，算出某用户某单可用京豆的上下限，并调 OCS 把京豆金额拆分到 SKU）。支持主站、京喜/云站点、B 商城三套差异化抵扣逻辑。[arch-analysis §1]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 抵扣规则配置（站点兑换比率/抵扣比例/类型/启用门槛/黑名单/用户专属规则） | bean-deduction-rule | bean_deduction_rule_detail 表 + Edit JSF 写入（BeanDeductRuleEditJsfFacadeImpl） |
| 抵扣计算逻辑（站点路由/屏蔽链/上下限算法/整除/全球购击穿/费项分摊编排，限结算 client SDK 算法/编排） | bean-deduction-rule | client SDK（BeanDeductionRuleCommonService 路由 + 三套引擎）；运行态执行结果/SKU 拆分 SoT 归 jingbean-core，见下注 |

> 注（边界澄清，避免误判 SoT）：
> - **本仓"抵扣计算逻辑"SoT 限定为：规则配置 + 结算 client SDK 的算法/编排（client 包 `BeanDeductionRuleCommonService` 路由 + 三套引擎 + OCS 调用编排）**。同域 jingbean-core 另有一套**同名但物理独立**的运行态抵扣引擎（`com.jd.jingbean.core.domain.deduction.rule.BeanDeductionRuleService` + `BeanDeductionRuleBaseService`，统一支付链路内），与本仓**无编译依赖**（不 import、pom 无互引），其"抵扣计算执行结果 + SKU 拆分"运行态真源归 jingbean-core。两侧类名雷同但不互为调用方，**不重复声明同一 SoT**；跨应用去重登记由中央在 domains/finance/cross-app-rules.md 处理（Phase 4）。[本仓 client 包 vs jingbean-core domain 包，两处 package 不同、无互引；jingbean-core responsibilities.md SoT 注互证]
> - **规则表达式的运行态真源在下游 jingbean 核心**：calc SDK 实际经 `RuleQueryApiImpl.getRule → BeanDeductionRuleQueryApi.queryRule`（jingbean 核心 JSF）取站点规则表达式与用户规则；本仓 web/RuleQueryApiImpl 是适配/包装层。配置写入落本仓 `bean_deduction_rule_detail` 表，但运行态分发口径需与 jingbean 核心对齐。[RuleQueryApiImpl.java:40-50；arch-analysis §10 边界提示2]
> - **金额拆分算法在 OCS（com.jd.ofc.ocs）**：本仓只是调用方 + 结果包装；OCS 拆分细节（每件 0.1 元保留、击穿判定的拆分实现）归 OCS/订单费用域。本仓只持有"何时调、保留多少、击穿如何处置"的产品规则。[arch-analysis §10 边界提示1]
> - **B商城豆种余额/台账由结算页入参传入**（userBeanBalanceInfos）；本仓只做上下限计算，豆种发放/记账归 balance/income 域。[arch-analysis §10 边界提示4]

## 做什么（职责清单）

- **站点差异化抵扣路由**：按站点把请求分发到三套抵扣引擎——主站集合{301京东,305七鲜,321一号店,325京喜拼拼,350华冠}走主站引擎；323京喜+云站点{405,406,407,9999}走京喜引擎；isBmall=true 走 B商城引擎。[BR-DED-01/02]
- **规则表达式分级执行引擎**：规则按优先级分桶（-1站点抵扣方式/0屏蔽/1兜底+普通用豆/2组套子品），用 QlExpress 表达式匹配用户身份与京享值。[BR-DED-03/11]
- **黑名单四级屏蔽链**：按优先级依次跑百万商家C店标(-1)→商品标(0)→类目(1)→商家(2)，命中即阻断该 SKU。[BR-DED-04/44]
- **可用豆上下限计算**：两种抵扣类型算上限（最高比例 / 最低实付），与京豆余额取 min。[BR-DED-05/06/07]
- **到手价试算 PreCalc**：按 1单1品1件预估单 SKU 可抵京豆，仅主站支持，最多 100 个 SKU，四道校验。[BR-DED-12/13/14/15]
- **整单/部分抵扣模式**：整单（任一 SKU 命中黑名单则整单不可用）/ 部分（仅排除命中 SKU 并扣减订单金额）。[BR-DED-08/09]
- **全球购 OCS 拆分防击穿**：全球购商品调 OCS 拆分每件保留 0.1 元，校验最大用豆拆分后是否击穿。[BR-DED-16/17]
- **B商城多豆种上下限计算**：区分品牌豆/品类豆/平台豆/品牌+品类/公司专属豆，规则豆顶格使用、不足再叠加通用豆。[BR-DED-23/24/25/43]
- **公司专属豆混单管控**：含 companyBean 标识的商品只能用对应公司豆，整单出现未打标/打不同标即不可用。[BR-DED-26/27/52]
- **抵扣规则配置读写（运营后台）**：对运营平台暴露站点规则 CRUD、用户规则 CRUD、商品标黑名单（黑名单接口当前封闭）。[BR-DED-19~22/39~42]
- **用户维度专属规则管理**：运营按站点+渠道建用户专属抵扣比例规则，绑定/解绑 pin，规则变更异步同步 JimDB 缓存 + 补偿 Job。[BR-DED-32~38]
- **京豆金额费项分摊编排**：调 OCS 把京豆金额按费项/SKU 拆分，区分普通豆/营销豆两段分摊。[BR-DED-46/47]
- **B商城积分→京豆切换**：DUCC 开关控制把对外兑换比率改写为 100:1 并取整。[BR-DED-49]

## 不做什么（边界）

- 不做京豆发放/消费/过期的台账落账（归 jifen-soa / marketingbeans）
- 不做规则表达式的存储与生成真源（运行态由下游 jingbean 核心返回，本仓适配；本仓只持有配置写入与计算逻辑）
- 不做金额拆分算法实现（在 OCS，本仓只调用 + 包装结果）
- 不做 B商城豆种发放/记账（余额由结算页入参传入，归 balance/income 域）
- 不做喜豆/区区币/极速金币/泰国/印尼等其他积分品种的业务规则（仅提供站点路由映射，落地仍以京豆 301 为主）

## 在组织中的位置

- **上游（调用方）**：
  - 运营平台 → BeanDeductRuleEditJsfFacade / BeanDeductRuleQueryJsfFacade（JSF）：规则、用户规则、黑名单读写
  - 结算系统 → 集成 client SDK（deductionRuleCalc / deductionRulePreCalc / allocateBeanAmountToFeeTypes）做实时抵扣计算与费项分摊
- **下游（被调方）**：
  - jingbean 核心 → BeanDeductionRuleQueryApi（JSF）：取规则表达式与用户规则（运行态真源）
  - OCS（OcsCalculationService）→ 京豆金额按比例拆分到 SKU、全球购击穿校验、费项分摊
  - JimDB（CacheService）→ 用户 pin 规则 Hash 缓存、分布式锁
  - DUCC（Laf @LafValue）→ 动态开关/限值
  - BU 主数据（tp-common）→ BU.getBU / SaleSite.isBmall / Channel.getTag 判站点类型与渠道标
  - JSS 对象存储 → 文件上传；UMP → Profiler 监控埋点

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
