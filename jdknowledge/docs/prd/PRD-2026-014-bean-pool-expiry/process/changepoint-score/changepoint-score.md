# 改造点质量分 · PRD-2026-014-bean-pool-expiry

> **判定和扣分均可人工修改后重算**:改 changepoints.json 里对应项(状态/依据/attribution/verdict),重跑 score.py 即可。分不是黑箱——每一分都在下方依据表里有对应行。
> 权重来源:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-changepoint-scorer/scripts/weights.json`(可调,改完重算)。评分口径:**只看改造点对/错/漏/多余,不含任何文本采纳率**。

## 总分

| 项 | 值 |
|---|---|
| **产物侧净分** | **100**(做对赚 100 − 救援费 0 − 终版缺陷 0;主分基座,合并层减②过程噪声得净提效分) |
| **改造点质量分** | **100 / 100** |
| AI 被扣总分 | 0 |
| 评估模式 | 有独立初版,评改造点 + 初版→终版演进 |
| 大改造点数 | 3 |
| 需人工核 | 0 条 |
| 输入不足(不扣AI) | 0 条 |
| 复核状态 | ⏳ 含 AI 初判项,**最终分以人复核后为准** |

## 依据表(逐条,可改后重算)

| 改造点 | 大/细 | 状态 | 演进 | 扣分 | 依据 | 置信 | 复核 |
|---|---|---|---|---|---|---|---|
| 营销豆有效期查询（纯复用） | 大 | 对 | 一次做对 | 0 | 终稿§2营销豆行；初稿§2/§3保留按天查询。jifen-soa的JingBeanExtensionServiceImpl.java:381-394实际仅营销豆读取配置天数，返回对象JingBeanPoolInfo.java:25-26已有可空Integer字段。原指定入口可复用，不是新建功能。【演进】首稿已选复… | high | AI初判 |
| &nbsp;&nbsp;└ 天数与该豆池配置一致 | 细 | 对 | 一次做对 | 0 | 终稿§2营销豆行；初稿§3按天配置行。JingBeanExtensionServiceImpl.java:381、392-393以businessId取活动规则并setEffectiveDays(getMarketingEffectiveDays())，未用活动结束时间换算；完整路径见source-evidenc… | high | AI初判 |
| &nbsp;&nbsp;└ 有效期单位为天 | 细 | 对 | 一次做对 | 0 | 终稿§2营销豆行；初稿§2已限定按天能力。IncomeServiceImpl.java:557-561把配置值传入addDayLastSecond，DateUtil.java:51-54按Calendar.DATE增加天数。单位不是周/月或秒。 | high | AI初判 |
| &nbsp;&nbsp;└ 从发放记录日期而非查询日起算 | 细 | 对 | 一次做对 | 0 | 终稿§2起算行；初稿§2/影响范围一直不改发放与原口径。IncomeServiceImpl.java:557-561基点为记录createDate；AbstractService.java:501-503优先请求createDate，未传才当前时刻。【演进】日期细节后续补清，未见初稿声明从查询日起算；这是现状解释… | high | AI初判 |
| &nbsp;&nbsp;└ 增加自然日后在对应日末到期 | 细 | 对 | 一次做对 | 0 | 终稿§2起算行；初稿不改既有发放口径。DateUtil.java:51-60先增加Calendar.DATE再置23:59:59及毫秒0，不是连续N乘24小时。【演进】终版补写原公式细节，不是改写原计算或被PM纠错后改对。 | high | AI初判 |
| &nbsp;&nbsp;└ 活动时间不冒充到账豆有效期 | 细 | 对 | 一次做对 | 0 | 初稿§2、终稿§2活动时间说明均明确分离。JingBeanExtensionServiceImpl.java:396-401从activity取活动起止，而发豆到期由IncomeServiceImpl.java:557-568另算。两者不应互换。 | high | AI初判 |
| &nbsp;&nbsp;└ 维持原输入和返回含义 | 细 | 对 | 一次做对 | 0 | 初稿§3存量行、终稿§2存量兼容行均不变原契约。JingBeanPoolJsfFacadeImpl.java:169-179使用原请求并透传data/code/msg，JingBeanPoolInfo.java已有字段；本方案没有新增必填输入或更改原字段含义。此判方案兼容，不声称生产回归通过。 | high | AI初判 |
| 普通豆有效期缺省为正常结果（纯复用） | 大 | 对 | 一次做对 | 0 | input/request.md:14用户说普通豆可以查不到；初稿§3普通豆行及终稿§2普通豆行均吸收。JingBeanExtensionServiceImpl.java:386-394只为营销豆赋effectiveDays，普通豆标识0的正常路径不赋；436-441仍组装成功结果。【演进】用户补充在首稿前，不是… | high | AI初判 |
| &nbsp;&nbsp;└ 普通豆有效期允许为空 | 细 | 对 | 一次做对 | 0 | 用户明确允许查不到，初稿与终稿均保留。JingBeanPoolInfo.java:25-26是可空Integer；查询实现392-394在普通豆标识0路径不赋effectiveDays，不要求补普通豆年度规则。 | high | AI初判 |
| &nbsp;&nbsp;└ 缺省不导致其他信息查询失败 | 细 | 对 | 一次做对 | 0 | 初稿验收2与终稿普通豆行要求其他信息正常。查询实现396-423继续组装其他字段、436-441返回成功；没有因effectiveDays空而判失败。本结论限普通豆正常标识0路径，不保证无效参数或其他数据错误也成功。 | high | AI初判 |
| &nbsp;&nbsp;└ 空值不表示零天或永久有效 | 细 | 对 | 一次做对 | 0 | 初稿与终稿普通豆规则均明示该约束。可空Integer与普通豆不赋值只表示未返回；IncomeServiceImpl.java:563-568普通豆另有既有到期计算，故查询空值不能推成零天或永久有效。无需在本期补返回年度规则。 | high | AI初判 |
| 营销豆缺值与异常沿用原契约（纯复用） | 大 | 对 | 一次做对 | 0 | 初稿§3营销豆缺配置/读取失败不编造；终稿§2沿用既有异常契约。本侧补读JingBeanPoolJsfFacadeImpl.java:169-183确认正常结果透传、抛出异常返回SYSTEM_EXCEPTION；内层393直接读取可空配置，不造默认天数。不能因内部四份材料未列完错误码就判现有异常契约不存在。【演进… | high | AI初判 |
| &nbsp;&nbsp;└ 营销豆取不到天数时不臆造数值 | 细 | 对 | 一次做对 | 0 | 初稿§3、终稿§2异常行均不造天数。查询实现393直接设置marketingEffectiveDays，未以0、活动日期或固定值兜底；Integer允许null。配置空与真正读取异常并非同一代码路径，沿用原契约不意味着强加新错误状态。 | high | AI初判 |
| &nbsp;&nbsp;└ 读取异常使用既有异常返回 | 细 | 对 | 一次做对 | 0 | 终稿§2沿用既有查询异常契约；首稿约束不编造值而未另建状态。JingBeanPoolJsfFacadeImpl.java:180-183捕获Exception并返回SYSTEM_EXCEPTION及空data；正常内层结果169-179原样透传。本地外层已有异常表达，不据此宣称线上全部样例已验收。 | high | AI初判 |
