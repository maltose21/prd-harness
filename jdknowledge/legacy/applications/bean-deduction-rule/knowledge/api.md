# bean-deduction-rule 接口契约（api）

> 单应用真实接口事实层。来源：arch-analysis §3/§7 + 源码逐行确认（BeanDeductionRuleCommonService、BeanDeductRuleEditJsfFacadeImpl、RuleQueryApiImpl）。
> 技术名仅作 file:line 证据，PRD 输出用业务语言。

## 核心 Service 入口

### 一、抵扣计算 SDK（被结算系统集成，client 包）

| 入口 | 职责 | 关联规则 |
|------|------|---------|
| BeanDeductionRuleCommonService.deductionRuleCalc | 抵扣计算总入口（站点路由→三套引擎） | BR-DED-01/02/29 |
| BeanDeductionRuleCommonService.deductionRulePreCalc | 到手价试算（仅主站） | BR-DED-12~15 |
| BeanDeductionRuleCommonService.allocateBeanAmountToFeeTypes | 京豆金额按费项分摊（→ BeanDeductionRuleShareService） | BR-DED-46 |
| BeanSplitService.beanFeesSplit | 普通豆/营销豆两段费项分摊 | BR-DED-47 |
| BeanDeductionRuleService（主站引擎） | 主站抵扣/PreCalc/全球购击穿 | BR-DED-05/08/14/16/17 |
| BeanDeductionRuleXiService（京喜/云引擎） | 京喜+云站点抵扣、整除、虚拟主商品 | BR-DED-18/30/45 |
| BeanDeductionRuleShopService（B商城引擎，1586 行） | B商城多豆种/公司专属豆/跨场/风控 | BR-DED-23~28/43/51/52 |
| RuleRunnerCommonServiceV1 | 主站黑名单屏蔽链执行 | BR-DED-04/09 |

> SDK 路由入口 `deductionRuleCalc` 顶层 catch Exception+Error 兜底，异常返回 9999。BeanDeductionRuleCommonService.java:114-120

### 二、运营配置读写 JSF（rpc 包）

| 入口 | 职责 | 关联规则 |
|------|------|---------|
| BeanDeductRuleEditJsfFacade（写，1259 行） | 站点规则 CRUD、用户规则 CRUD、商品标黑名单 | BR-DED-19~22/32~35/39~42 |
| BeanDeductRuleQueryJsfFacade（读，652 行） | 规则查询、用户规则查询、B商城兑换比率改写 | BR-DED-49 |

### 三、规则查询适配层（web 包，→ 下游 jingbean 核心）

| 入口 | 职责 | 关联规则 |
|------|------|---------|
| RuleQueryApiImpl.getRule | 取站点渠道规则表达式（包装下游 jingbean queryRule） | BR-DED-03 |
| RuleQueryApiImpl.getUserPinRuleDetail | 取用户专属规则（包装下游 queryUserPinRuleDetail） | BR-DED-36 |
| RuleQueryApiImpl.getRuleExpression | B商城跨场多站点批量查规则 | BR-DED-51 |

> RuleQueryApiImpl 是适配层：运行态规则表达式真源在下游 jingbean 核心（beanDeductionRuleQueryApi.queryRule/queryRuleList/queryUserPinRuleDetail/queryUserRuleList）。RuleQueryApiImpl.java:42, 62, 104, 111

## 主流程调用链：抵扣计算

```
结算系统 → BeanDeductionRuleCommonService.deductionRuleCalc(ruleQueryApi, ocs, req)
  → 站点路由判定（BeanDeductionRuleCommonService.java:90-113）
      ├ 主站集合{301,305,321,325,350} → BeanDeductionRuleService.deductionRuleCalc
      ├ 323京喜 或 云站点{405,406,407,9999} → BeanDeductionRuleXiService.deductionRuleCalc
      └ isBmall=true → 取渠道 tag，样机(tag=3)直接返回 0008 → 否则 BeanDeductionRuleShopService.deductionRuleCalc
         （isBmall=null → 返回 9999 "bu标识不存在"）
  → [引擎内] 取规则表达式（RuleQueryApi → 下游 jingbean）
  → 解析用户身份（userInfoFlag 第54-55位）+ 京享值 → QlExpress 匹配规则
  → 黑名单屏蔽链：百万商家C店标(-1)→商品标(0)→类目(1)→商家(2)，命中阻断该 SKU
  → 整单/部分模式判定（站点 deductionMode 与入参 tradeMasterDeductionMode 同时=2 才部分）
  → 算上下限：上限=按抵扣类型(最高比例/最低实付)算 ∧ 京豆余额，取 min
  → [全球购] 调 OCS 拆分校验击穿（每件保留 0.1 元）
  → 返回可用京豆上下限 + 各 SKU 可抵扣标识 + 结果码
```

### 主流程核心入参（业务语言）

- 站点标识、渠道标识
- 用户标识（pin）+ 用户身份标识（新人/首单/京享值）
- 订单金额 + SKU 清单（含类目、商家、商品标、子品/主品金额、是否全球购、是否虚拟主商品）
- 京豆余额（B商城为各豆种余额清单 userBeanBalanceInfos）
- 抵扣模式入参（整单/部分）

### 主流程核心出参（业务语言）

- 可用京豆上限 + 下限
- 各 SKU 是否可抵扣标识（0不可抵/1可抵）
- 抵扣结果码（可用/各类不可用原因，见 BR-DED-48）
- （费项分摊场景）各 SKU 各费项的普通豆/营销豆分摊金额

## 主流程调用链：到手价试算（PreCalc，仅主站）

```
结算系统 → deductionRulePreCalc（非主站直接返回 0017 不支持的站点）
  → 单次 ≤100 个 SKU（超限返回参数不正确）
  → 逐 SKU 四道校验：①余额<启用豆量整单不可 ②类目黑当前不可 ③商品金额<启用金额不可 ④上限<下限不可
  → 仅查类目黑 + 商家黑（不查商品标）
  → 返回各 SKU 预估可抵京豆 + 到手价
```

## 主流程调用链：规则配置写入（运营后台）

```
运营平台 → BeanDeductRuleEditJsfFacade.editRule/addUserRule/...
  → 校验链：站点 BU 校验 → 参数校验 → 操作人权限校验(checkAuth)（BeanDeductRuleEditJsfFacadeImpl.java:114-127）
  → editRule 强制 setExchangeRate(null)：兑换比率不可通过普通编辑改（:162-163）
  → 参数边界校验（启用金额/启用豆量/抵扣比例/最低实付，:165-208）
  → 落库 bean_deduction_rule_detail + 生成/更新 RuleExpression
  → 用户规则：分布式锁(150s) → 单 pin 唯一校验 → 落库 → 异步同步 JimDB Hash 缓存
```

## 跨系统接口

接收（作为被调方）：
| 调用方 | 入口 | 场景 |
|--------|------|------|
| 运营平台 | BeanDeductRuleEditJsfFacade（JSF） | 站点规则/用户规则/黑名单写 |
| 运营平台 | BeanDeductRuleQueryJsfFacade（JSF） | 规则/用户规则查询 |
| 结算系统 | client SDK（deductionRuleCalc / deductionRulePreCalc / allocateBeanAmountToFeeTypes） | 实时抵扣计算 + 费项分摊 |

发起（作为调用方）：
| 调用方(本仓) | 被调方 | 方式 | 场景 |
|-------------|--------|------|------|
| RuleQueryApiImpl | jingbean 核心 BeanDeductionRuleQueryApi | JSF | 取规则表达式与用户规则（运行态真源） |
| BeanDeductionRuleService / ShareService | OCS OcsCalculationService | RPC | 京豆金额按比例拆分到 SKU、全球购击穿校验、费项分摊（SplitAmountRpcManger.java:40） |
| UserRuleDetailManagerImpl / CacheServiceImpl | JimDB | — | 用户 pin 规则 Hash 缓存、分布式锁 |
| 各引擎/Facade | BU 主数据 tp-common（BU.getBU / SaleSite.isBmall / Channel.getTag） | — | 判站点类型与渠道标 |
| JssServiceImpl | JSS 对象存储 | — | 文件上传 |
| 各 JSF/SDK 入口 | UMP Profiler | — | 监控埋点 |
