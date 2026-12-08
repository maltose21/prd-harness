# bean-deduction-rule 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：arch-analysis §4/§5/§6/§10（代码验证）。PM 背景待沉淀处已标注。

## 已知风险点（来自代码事实）

- **抵扣类型双枚举编码同值、语义文案不同**：client SDK 的 DeductionTypeEnums（0=最高比例/1=最低实付）与 common 配置层 DeductionTypeEnums（0=最高比例/1=最高实付）编码一致但文案不同。写 PRD / 配置时必须分清来源，否则"最低实付"与"最高实付"会被误读。[BR-DED-06/07]
- **商品标黑名单增删接口当前封闭**：addWaresFlagBlacklist / delWaresFlagBlacklist 硬编码返回"当前接口未开放"（B商城一期不需要）。涉及商品标黑名单的需求需先确认接口是否已开放。[BR-DED-39]
- **兑换比率不可经普通编辑修改**：editRule 强制把 exchangeRate 置空；只有兜底规则(ruleType=-1)能改兑换比率，且改时级联更新站点 + 同站点所有规则详情 + 所有表达式 result 的 exchangeRate。误以为普通编辑能调兑换比率会导致配置不生效。[BR-DED-19/20/21]
- **B商城积分→京豆兑换比率改写**：开关开时对外查询兑换比率被改写为 100:1 并取整，对外展示口径与底层配置不一致。属较新分支(medium)，依赖下游数据语义。[BR-DED-49]
- **风控/样机/负账号等多路整单阻断**：B商城风控命中(0031)、样机渠道(0008)、负账号(0021) 等均可导致整单不可用豆；整单 vs 部分模式下同一黑名单命中的处置完全不同（整单全单不可用 / 部分仅扣减命中 SKU）。[BR-DED-09/28/29]
- **全球购击穿致整单不可用**：全球购商品 OCS 拆分每件保留 0.1 元，最大用豆拆分后剩余豆数<下限则整单不可用(0016)；这是"防击穿"的副作用，需在产品侧说明用户可感知影响。[BR-DED-16/17]
- **用户 pin 缓存依赖开关 + 补偿 Job 的最终一致**：pinKeySyncWriteJimSwitch=0 时不同步写 JimDB，依赖补偿 Job（默认开，约 10 分钟一次）兜底；缓存 TTL 24 小时。规则变更后短时间内运行态可能读到旧缓存，非实时生效。[BR-DED-36/37/38]
- **PreCalc 屏蔽口径与正式抵扣不一致**：PreCalc 仅查类目黑+商家黑，不查商品标；正式抵扣走完整四级屏蔽链。到手价试算结果可能与实际抵扣存在偏差。[BR-DED-14/15]

## 边界与归属提示（arch-analysis §10，写 PRD 时易误判）

- **OCS 拆分能力非本域**：金额拆分逻辑实际在 OCS（com.jd.ofc.ocs），本仓只是调用方+结果包装。0.1 元保留、击穿判定的拆分细节归 OCS/订单费用域；本仓只持有"何时调、保留多少、击穿如何处置"的产品规则。
- **规则表达式运行态真源在下游 jingbean 核心**：getRule/queryRuleList 的规则表达式由 jingbean 核心服务返回，本仓 web/RuleQueryApiImpl 是适配层。规则的存储与生成口径需与 jingbean 核心仓对齐（配置写入落本仓表，运行态分发对齐下游）。
- **多积分体系信号**：PointsTypeToSiteEnums 含喜豆/区区币/极速金币/泰国/印尼积分→站点映射，说明本平台被多积分品种复用，但落地仍以京豆(301)为主，其余积分种归各自业务域，本仓仅提供站点路由。
- **B商城多豆种余额/台账在外部**：账户余额与豆种台账由入参传入(userBeanBalanceInfos)，本仓只做上下限计算，豆种发放/记账归 balance/income 域。

## 配置开关 / 降级（DUCC，DuccDeductionConfig.java）

| 开关/配置 | 默认 | 作用 |
|-----------|------|------|
| pinKeySyncWriteJimSwitch | 0 关 | 用户 pin 规则是否同步写 JimDB |
| bindUserPinWriteCacheWorkSwitch | 1 开 | 已绑 pin 写缓存补偿 Job 开关 |
| bindUserPinWriteCacheThreadNum | 2 | 补偿 Job 线程数 |
| bmallTransJingDouSwitch | false | B商城积分切京豆总开关 |
| userRulePinLimits | 200 | 单次操作绑 pin 数上限 |
| userRuleBindingPinLimits | 1000 | 单规则绑 pin 总数上限 |
| siteChannelHaveUserRuleLimit | 10 | 站点渠道下用户规则数上限 |
| userRuleNameLengthLimit | 30 | 用户规则名长度上限 |
| userRuleDeductionRatioMax/Min | 99/1 | 用户规则抵扣比例区间 |
| queryUserRuleDetailLimits | 10 | Job 单次抽规则数 |
| queryPinSizeLimits | 1000 | Job 单次抽 pin 数 |

> 降级：所有 JSF/SDK 入口用 UMP Profiler 埋点，异常 catch 返回 9999/降级码；calc 入口顶层 catch Exception+Error 兜底（BeanDeductionRuleCommonService.java:114-120）。

## 历史决策背景（待 PM/研发补充）

- 三套抵扣引擎（主站/京喜云/B商城）拆分的历史动机与演进时间线 — ⚠️ [需PM/研发补充]
- 商品标黑名单接口"当前未开放"的开放计划 — ⚠️ [需PM/研发确认]
- B商城积分→京豆切换的业务背景与灰度范围 — ⚠️ [需PM补充]

## 历史坑与已排除方案

- [待PM/研发补充]
