# bean-deduction-rule 业务规则（权威正文）

> 本文件为 BR 权威副本。domains/finance 只保留注册表/索引指向此处。
> 来源：源码逐行核验（~/jd-repos/bean-deduction-rule，codegraph 已索引）。本轮重写时对每条 BR 比对了实际源码，锚点改为 ClassName.method（去行号），冲突/编造已修。
> BR ID 前缀 `BR-DED-`（本应用为抵扣域正主，独占此前缀）。注：jingbean-core 抵扣计算执行域已改名 `BR-DCAL-001~003`，本仓不冲突，亦与 BR-INC/CSM/BAL/POP/ACT 无冲突。
> 置信度：高=读过代码确认；中=部分代码推断；待验证=未确认。

## 站点路由 / 积分映射

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-DED-01 | 站点路由：主站集合{301京东,305七鲜,321一号店,325京喜拼拼,350华冠}走主站引擎；323京喜或云站点走京喜引擎；其余按 isBmall 判定，isBmall=true 且渠道非样机走 B商城引擎，否则兜底走京喜引擎；isBmall 返回 null 报"bu标识不存在"(9999)。 | BeanDeductionRuleCommonService.deductionRuleCalc | 高 |
| BR-DED-02 | 云站点白名单写死：405/406/407（宜宾三江汇海 B2C/B2B/B2P）、9999（极狐测试）。 | BeanDeductionRuleCommonService.isCloudSite | 高 |
| BR-DED-50 | 积分类型→站点映射：京豆0→301、喜豆2→325、极速金币4→320、泰国5→1、印尼6→4；pointsType 为空返回原站点，不在枚举内返回 null。⚠️ 区区币虽配 pointsType=2→330，但喜豆同为 2→325 排在前，首匹配命中即返回，区区币 330 实际不可达（getSiteByPointsType(2) 恒返 325）。 | PointsTypeToSiteEnums.getSiteByPointsType | 高 |

## 规则引擎 / 抵扣类型 / 整除

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-DED-03 | 规则优先级语义固定（按 priority 分桶）：-1 站点抵扣方式(最高)、0 屏蔽、1 兜底/普通用豆、2 组套子品。 | Constants（SITES_DEDUCTION_MODE_PRIORITY_VALUE/PING_BI_PRIORITY_VALUE/DEFAULT_PRIORITY_VALUE/SUB_SKU_PRIORITY_VALUE） | 高 |
| BR-DED-06 | 抵扣类型(client SDK)：0=最高比例抵扣 MAXIMUM_PERCENTAGE_DEDUCTION，1=最低实付抵扣 MINIMUM_PAID_DEDUCTION。 | client.emuns.DeductionTypeEnums | 高 |
| BR-DED-07 | 抵扣类型(配置层 common)：0=最高比例 DEDUCTION_RATIO，1=最高实付 DEDUCTION_PAID（文案与 SDK 不同，编码一致）。 | common.enums.DeductionTypeEnums | 高 |
| BR-DED-10 | 用户新人标识解析：从 userInfoFlag 第 54-55 位截取(substring(54,55))。主站/京喜/B商城三引擎各有同名方法（BeanDeductionRuleService、XiService、ShopService），均为同一截取逻辑。 | BeanDeductionRuleService.parseUserMarkField（XiService/ShopService 同名） | 高 |
| BR-DED-11 | 用户身份枚举：-1全部、0首单用户、1非首单用户。 | UserMarkEnums | 高 |
| BR-DED-18 | 京喜引擎兑换整除：上限向下取整到 (兑换比率/gcd(兑换比率,100)) 的整数倍，保证换算成钱整除到分（仅京喜 calcUpperLimit 末尾调用）。 | DeductionProcessor.adjustUpperLimitForCentDivisibility（BeanDeductionRuleXiService.calcUpperLimit 调用） | 高 |
| BR-DED-31 | 子品金额优先：组套商品若子品有金额(合计>0)按子品合计算，否则用主品金额；通过组套子品表达式(priority=2)判定是否子品。 | DeductionProcessor.getSkuRealityAmount | 高 |

## 黑名单屏蔽链 / 风控 / 样机

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-DED-04 | 黑名单屏蔽链按优先级执行：百万商家C店标(-1)→商品标(0)→类目(1)→商家(2)，单个 SKU 命中一个即 break 阻断。 | DeductionFilterEnums.filter；RuleRunnerCommonServiceV1.checkRecordAndGetHitType | 高 |
| BR-DED-09 | 整单模式任一 SKU 命中黑名单→整单不可用并返回该黑类码；部分模式扣减命中 SKU 金额后继续。全部命中且同一种类返单类码，多种共存返"含黑名单"(0015)。 | RuleRunnerCommonServiceV1.buildDeductionRuleResult / buildResultHitRule | 高 |
| BR-DED-15 | PreCalc 仅查类目黑 + 商家黑两种屏蔽（不查商品标）。 | BeanDeductionRuleService.deductionRulePreCalc | 高 |
| BR-DED-28 | 风控黑名单：B商城按 pin_black==<pin> 表达式（优先级0）命中则整单不可用(0031 当前用户因风控不可用豆)，用户维度不分场。 | BeanDeductionRuleShopService.getPinBlackRuleProcess | 高 |
| BR-DED-29 | 样机商品不可用豆：渠道 tag=3(PROTOTYPE_TAG) 时，B商城路由直接返回 0008；B商城引擎内逐 SKU 渠道样机置不可抵。 | BeanDeductionRuleCommonService.deductionRuleCalc；BeanDeductionRuleShopService.fillSkuRuleDetail | 高 |
| BR-DED-40 | 商品标黑名单写入即生成屏蔽表达式：waresFlag==<flag>_<value>，优先级 0，挂兜底渠道(ruleDetailId=-1, channelRuleId=兜底)；查询过滤 yn=有效。 | WaresFlagBlacklistManagerImpl.buildInsertRuleExpression | 高 |
| BR-DED-44 | 百万商家C店标三字段拼接：venderBizid##companyType##venderColType，缺值 @@ 占位，三者任一缺则不生成，venderBizid 一标多值按逗号拆分逐个生成 waresFlag。 | DeductionFilterEnums.BWSJ_WARE_FLAG | 高 |
| BR-DED-45 | 京喜自然人标识 vender_bizid 一标多值：按逗号拆分(如 ,JXZ002,)逐值生成 waresFlag 参与屏蔽。 | BeanDeductionRuleXiService.parseSkuWaresFlag | 高 |

## 抵扣计算 / 上下限 / 模式 / PreCalc

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-DED-05 | 抵扣上限算法（主站）：最高比例抵扣=订单金额×(比例/100)×兑换比率；最低实付抵扣=(订单金额−最低实付额)×兑换比率；两者均与京豆余额取 min(intValue截断)。 | BeanDeductionRuleService.calcUpperLimit | 高 |
| BR-DED-08 | 整单/部分模式判定(主站)：仅当结算页入参 tradeMasterDeductionMode 与京豆站点 deductionMode 都=2 时才按 SKU 部分抵扣，否则整单。 | BeanDeductionRuleService.getDeductionMode | 高 |
| BR-DED-12 | PreCalc 到手价仅主站支持，非主站返回"不支持的站点"(0017)。 | BeanDeductionRuleCommonService.deductionRulePreCalc | 高 |
| BR-DED-13 | PreCalc 单次最多 100 个 SKU(PRE_CALC_SKU_COUNT_MAX)，超限或空返回参数不正确(0006)。 | BeanDeductionRuleService.deductionRulePreCalc | 高 |
| BR-DED-14 | PreCalc 四道校验顺序：①余额<启用豆量整单不可 ②类目黑/商家黑当前不可 ③商品金额<启用金额不可 ④上限<下限不可，逐 SKU 设可抵金额。 | BeanDeductionRuleService.deductionRulePreCalc | 高 |
| BR-DED-30 | 虚拟主商品(skuType=SKU_TYPE_MAIN=1)不参与抵扣计算：标记不可用但不扣减金额（京喜组套场景）。 | BeanDeductionRuleXiService（SKU_TYPE_MAIN 判定） | 高 |

## 全球购 OCS 拆分防击穿

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-DED-16 | 全球购商品 OCS 拆分每件保留 0.1 元(reserveAmount=0.1)，非全球购不保留；含全球购则整单 reservedAmountShareable 置开。 | BeanDeductionRuleService.buildBeanDeductionRuleSkuDetailReq | 高 |
| BR-DED-17 | 全球购击穿判定：最大可用豆 OCS 拆分后金额≥京豆金额则无浪费可用；有浪费但剩余豆数≥下限按剩余可用；剩余<下限则整单不可用(0016)。 | BeanDeductionRuleService.calOverSea | 高 |

## B商城多豆种 / 公司专属豆 / 跨场 / 积分切京豆

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-DED-23 | B商城账户分组：0品牌豆/1品类豆/2全品(平台/通用)豆/3品牌+品类/4公司专属。 | AccountGroupEnums | 高 |
| BR-DED-24 | 品牌+品类豆(组3)取交集：商品必须同时命中品牌且命中任一级品类(三级任一)才可抵；品类豆(组1)命中任一级即可，品牌豆(组0)命中品牌即可。 | BeanDeductionRuleShopService.handleSkuInfos | 高 |
| BR-DED-25 | 规则豆+通用豆组合：规则豆顶格用(下限=上限)，抵完仍未达上限再叠加通用豆(通用豆下限=0，上限=通用上限−规则上限)；通用豆单独时下限=规则设置下限。 | BeanDeductionRuleShopService.calcLowerLimit / setCommonBean | 高 |
| BR-DED-26 | 公司专属豆混单：全未打标可/全打同标可/部分打标或打不同标返回"出现不一样 companyBean"(0014)。 | BeanDeductionRuleShopService.parseCompanyUserFlag | 高 |
| BR-DED-27 | 含 companyBean 商品只能用公司豆：整单模式出现非公司豆商品→整单不可(0012)；部分模式扣减后继续；无公司豆规则返回 0011。 | BeanDeductionRuleShopService.getCompanyBeanFlagProcess | 高 |
| BR-DED-43 | 余额门槛(B商城)：通用豆单独≥下限即可；否则规则豆+通用豆组合任一≥下限即可；公司豆按公司名匹配账户(组4)≥下限。 | BeanDeductionRuleShopService.checkUserBeanBalanceInfos / checkCompanyBeanBalanceInfos | 高 |
| BR-DED-49 | B商城积分→京豆兑换：extMap isBmallTransJingDou=1 且 DUCC 开关(bmallTransJingDouSwitch)开时，对外查询兑换比率改写为常量 100；默认开关关=不改写。 | BeanDeductRuleQueryJsfFacadeImpl.processExchangeRate | 高 |
| BR-DED-51 | B商城跨场计算：下单场 + 各 SKU 所属场(buId+channelId)去重批量查规则，SKU 缺场信息时兜底用下单场(0013 不含场ID校验已注释停用)。 | BeanDeductionRuleShopService.getRuleExpressionsList | 高 |
| BR-DED-52 | 用户专属标 companyUser→自动打 companyBean：全未打标 SKU 时按 waresFlag==companyUser_xxx##companyBean=yyy 规则给未打标 SKU 补打公司豆标。 | BeanDeductionRuleShopService.parseCompanyUserFlag | 高 |
| BR-DED-53 | B商城切京豆上下限取整：切量标命中时，对各豆种(含通用豆，递归)上下限去小数取整。 | BeanDeductionRuleShopService.processUseBeanDetailResults | 高 |
| BR-DED-54 | 多豆种结果排序：通用豆排末位，其余按下限降序，依次设 sort(1递增，越小优先级越高)；checkLowerAndUpper 用规则统一下限(ruleResultDetail.lowerLimit)与各豆种上限比较，统一下限>该豆种上限则移除该豆种。 | BeanDeductionRuleShopService.sortUseBeanDetailResultList / checkLowerAndUpper | 高 |

## 配置读写校验 / 兑换比率权限 / 兜底规则约束

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-DED-19 | 兑换比率权限回收：editRule 参数校验强制 setExchangeRate(null)，不可通过普通编辑改兑换比率。 | BeanDeductRuleEditJsfFacadeImpl.checkParam | 高 |
| BR-DED-20 | 兜底规则(ruleType=-1)修改兑换比率时级联更新：站点兑换比率 + 同站点所有规则详情兑换比率 + 所有表达式 result 的 exchangeRate；非兜底规则编辑保留旧 exchangeRate。 | RuleDetailManagerImpl.updateRuleDetail | 高 |
| BR-DED-21 | 兜底规则约束：规则类型不可修改；兜底规则抵扣类型固定为 0 最高比例不可调、最低实付额不可改；仅兜底规则可改兑换比率。 | RuleDetailManagerImpl.copyNewRuleDetail | 高 |
| BR-DED-22 | 规则编辑参数边界：实物最低启用金额 1~9个9、启用豆量 1~9个9、抵扣比例(1,100]、最低实付金额 1~9个9，抵扣类型须为0或1。 | BeanDeductRuleEditJsfFacadeImpl.checkParam | 高 |
| BR-DED-39 | 商品标黑名单增删接口当前封闭：addWaresFlagBlacklist/delWaresFlagBlacklist 硬编码返回"当前接口未开放"（B商城一期不需要）。 | BeanDeductRuleEditJsfFacadeImpl.addWaresFlagBlacklist / delWaresFlagBlacklist | 高 |
| BR-DED-41 | 编辑用户规则禁跨场：入参站点须与规则归属站点一致，否则"规则id与站点不匹配"。 | BeanDeductRuleEditJsfFacadeImpl.editUserRule | 高 |
| BR-DED-42 | 写接口校验链顺序：站点 BU 校验→参数校验→操作人权限校验(checkAuth)。 | BeanDeductRuleEditJsfFacadeImpl.editRule | 高 |

## 用户专属规则管理 / 缓存同步 / 补偿 Job

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-DED-32 | 用户规则单 pin 唯一：每个 pin 在一个站点+渠道下只能绑定一个规则，已绑过的 pin 进 bindFailList 不再绑，新 pin 进 bindSuccList。 | BeanDeductRuleEditJsfFacadeImpl.addUserRule | 高 |
| BR-DED-33 | 用户规则数量限制(DUCC)：单次操作 pin≤200(userRulePinLimits)、单规则绑 pin≤1000、站点渠道下规则数≤10、规则名长≤30、比例 1~99。 | DuccDeductionConfig；BeanDeductRuleEditJsfFacadeImpl.addUserRule | 高 |
| BR-DED-34 | 新增用户规则加分布式锁：同站点+渠道同时只能一个操作(DEDUCT_ADD_USER_RULE_ 前缀,150s)，未获锁返回操作重复(RESULT_CODE_OPT_REPEAT)；缺渠道默认 -1。 | BeanDeductRuleEditJsfFacadeImpl.addUserRule | 高 |
| BR-DED-35 | 用户规则默认启用：创建后 status=启用，抵扣类型固定为比例(DEDUCTION_RATIO=0)。 | BeanDeductRuleEditJsfFacadeImpl.addUserRule | 高 |
| BR-DED-36 | 用户 pin 缓存同步开关：pinKeySyncWriteJimSwitch=1 才同步写 JimDB；缓存 key=siteId_channelId_pin。默认 0 关。 | UserRuleDetailManagerImpl；DuccDeductionConfig.pinKeySyncWriteJimSwitch | 中 |
| BR-DED-37 | 用户 pin 缓存补偿 Job：开关 bindUserPinWriteCacheWorkSwitch(默认 1 开)，多线程数默认 2(bindUserPinWriteCacheThreadNum)，单 pin 任务锁 10s。⚠️ taskJob 分布式锁实际 8 小时：枚举 USER_PIN_CACHE_TASK_JOB 值=60*8=480，运行时按 TimeUnit.MINUTES 应用(doTaskJob 加锁+续期)，故 480 分钟≈8 小时，并非枚举注释所写"8分钟"(注释假定了秒单位但代码用的是分钟)；任务约 10 分钟触发一次。 | UserRulePinCacheWorkServiceImpl.doTaskJob / handlerUserRuleDetail | 高 |
| BR-DED-38 | JimDB 缓存键：加规则锁(DEDUCT_ADD_USER_RULE_)150s、绑 pin 锁(DEDUCT_BINDING_USER_RULE_PIN_)150s。用户 pin 规则 Map(DEDUCT_USER_RULE_PIN_MAP) 枚举定义 24h，但写入用 hSet/hMSet 不传过期时间，24h TTL 实际未生效(为已定义未引用的死值)；taskJob 8 小时、task 10s 见 BR-DED-37。 | JimdbKeyEnums | 高 |
| BR-DED-55 | 缓存补偿 doTask 加删判定：规则 yn=删除 或 绑定 yn=删除 或 规则 status=禁用→hDel 删缓存；绑定 yn=有效 且 规则 status=启用→hSet 加缓存。 | UserRulePinCacheWorkServiceImpl.doTask | 高 |

## 京豆金额费项分摊

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-DED-46 | 费项分摊金额校验：金额≥0 且≤2位小数、普通豆+营销豆之和>0、各 SKU 费项总和=SKU 总额、所有 SKU 总额=普通豆+营销豆、费项UUID不可重复。 | BeanSplitService.checkBeanFeesSplitReq | 高 |
| BR-DED-47 | 普通豆/营销豆分摊：普通豆调 OCS 拆分，营销豆=费项金额−普通豆分摊金额；普通豆=0 则全营销豆，营销豆=0 则全普通豆。 | BeanSplitService.splitToFees | 高 |

## 抵扣失败结果码体系

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-DED-48 | 抵扣结果码体系：0000可用 / 0001该渠道无可用规则 / 0002类目黑 / 0003余额<启用豆量 / 0004订单<启用金额 / 0005上限<下限 / 0006参数不正确 / 0007商品标黑 / 0008样机渠道 / 0009账户规则豆为空 / 0010商品不符合规则 / 0011未配置companyBean规则 / 0012出现未匹配companyBean商品 / 0013不含场ID(已注释停用) / 0014出现不一样companyBean标识 / 0015含黑名单(标识/类目/商家多种共存) / 0016全球购OCS拆单失败 / 0017不支持站点 / 0018获取余额失败(枚举存在,本仓未引用) / 0019缺换单信息(同) / 0020勾选豆不在区间(同) / 0021负账号(同) / 0030商家黑 / 0031风控不可用 / 9000降级 / 9999系统异常。 | client.emuns.ResultEnums | 高 |
