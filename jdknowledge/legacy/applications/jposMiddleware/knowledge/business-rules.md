# jposMiddleware 业务规则（权威正文，代码真相）

> 本文件为 BR 权威副本（域：sep / 对外 SOA 中间件门面）。BR ID 前缀 **BR-JPOS-**（避免与 BR-INC/CSM/BAL/POP/ACT/DED/EXP 等冲突）。
> 真相源：`~/jd-repos/jposMiddleware` 源码逐文件复核。锚点列只写 ClassName.method（不写行号，行号易腐）。
> 置信度：高=已读代码确认 / 中=部分代码推断 / 待验证=未能确认。

## 归属说明

- 全部规则均为 **jposMiddleware 门面层规则**（参数校验/签名/豆池规则/风控拦截/多租户路由/退款尾差/抵扣规则/JOS 开放平台/互动/使用规则委托/缓存）。
- **门面层口径声明**：涉及积分增减的规则（发/扣/回滚/退豆）本仓只做**校验与委托**，实际落账（有效期/分桶/扣减顺序/过期）以下游 marketingbeans 台账为 Core 真相源；本仓规则描述的是"门面层做了什么校验/路由/计算"，不等于台账落账口径。

---

## 积分发放（Income）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-001 | 发豆三模式路由：传 accountNo→按账户发；传 useRuleDetail→按使用规则发；accountGroup=ALL→按平台规则发；三者全空报参数错误（incomeBeans param error），且前置 checkIncomeBeansParam 即已校验三者不能同空 | BeanIncomeBeansAdapterImpl.incomeBeans / .checkIncomeBeansParam | 高 |
| BR-JPOS-021 | 平台场不可发其他平台场的豆：跨场发豆(acrossBusinessId 非空)时若跨场目标也是平台场则拒绝（The platformBu cannot send other platformBu beans） | BeanIncomeBeansAdapterImpl.incomeBeans | 高 |
| BR-JPOS-022 | 平台场只能发 ALL 规则豆：发豆 accountGroup 非 ALL 时拒绝（the platformBu cannot send rule beans） | BeanIncomeBeansAdapterImpl.checkParamPlatformBU | 高 |
| BR-JPOS-023 | 平台场开关受控：是否启用平台场概念由 DUCC platformBuSwitch 控制（默认 false），关闭时平台场判定恒为 false | BmallAcrossBuEnum.isPlatformBu / DuccJposBizConfig.isPlatformBuSwitch | 高 |
| BR-JPOS-024 | 发豆 buId 必须与豆池 site 一致：activityRule.site 为空或与请求 buId 不等报 buId is illegal | BeanIncomeBeansAdapterImpl.checkParamPlatformBU | 高 |
| BR-JPOS-025 | 使用规则与场一致性：按 useRuleDetail 发豆时，规则 buId 必须与请求 buId 一致，否则报 buId and rule.buId mismatch | BeanIncomeBeansAdapterImpl.appendParamByUseRuleId | 高 |
| BR-JPOS-046 | orgId 缺省值：发豆/扣减/退款扣未传 orgId 时默认填 "6"（非订单相关）；逆向退款扣按原发放流水 orgId | BeanIncomeBeansAdapterImpl.toJPeasRequest / BeanConsumeBeansAdapterImpl.toJPeasRequest | 高 |
| BR-JPOS-054 | 大额发放日志：单笔发放量 > 配置阈值 awardLimitBeanLogs（默认 20000）时单独记审计日志（limitBeanError 通道）；阈值经 XmlConfig 门面读取的 DUCC 配置 awardLimitBeanLogs | JingBeanCommonRpcServiceImpl.incomeBeans / XmlConfigUtil.getXmlConfig | 高 |
| BR-JPOS-055 | 跨场发豆改写：平台场跨场发豆时重置目标豆池信息（businessId/site/callerId/tenantId/accountNo/useRuleDetail）、按跨场规则 key 重算签名并写跨场扩展标识(isAcross/platformBusinessId/platformBuId/platformTenantId) | BeanIncomeBeansAdapterImpl.resetBussinessInfo / .buildExtendValue | 高 |
| BR-JPOS-060 | 发放成功累加监控：仅发豆成功(0000)累加 AWARD_BEANS_NUM 及按 businessId 维度的发放量监控；幂等(0004)不累加不告警 | JingBeanCommonRpcServiceImpl.incomeBeans | 高 |

## 豆池规则校验（Validation）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-002 | 发豆阈值校验：豆池 issueThresholdNumber≠0 且发放量 > 阈值时拒绝（平台阈值超限），= 阈值放行 | BeanActivityRuleValidator.checkThresholdNumber | 高 |
| BR-JPOS-003 | 操作前豆池(活动)必须存在且状态=ONGOING，且当前时间在 startDate~endDate 之间，否则拒绝 | BeanActivityRuleValidator.checkRuleTime | 高 |
| BR-JPOS-004 | 豆池四元匹配：积分类型(pointsType)、场(buId/site)、租户(tenantId) 与豆池配置不一致报参数错误；豆池缺失报活动无效 | BeanActivityRuleValidator.checkPointTypeAndTenant | 高 |
| BR-JPOS-026 | 使用规则状态校验：发豆引用的使用规则状态为 DISABLE 时拒绝（useRule not started）；规则查不到报 invalid useRule | BeanActivityRuleValidator.checkUseRule | 高 |
| BR-JPOS-031 | 发豆过期时间合法性：传 expireDate 时必须不晚于明年年底且不早于当前时间，否则报 ExpireDate is illegal（含闰年/格式校验） | JingBeanParamInterceptor.checkExpireDate / ExpireTimeUtil.checkExpireTimeIllegalYear | 高 |
| BR-JPOS-040 | 积分精度校验：按 pointsType+amountType 取小数位 scale，传入小数位 > scale 报错；scale=0 且为整数小数(.00)时兼容截断 | PointValidator.checkAmount | 高 |
| BR-JPOS-053 | 扩展字段长度校验：extendValue 长度超过 DUCC extendValueLength（默认 2048）拒绝 | ValidationUtil.checkExtendValueLength / DuccJposBizConfig.getExtendValueLength | 高 |
| BR-JPOS-059 | 签名要素必填：发/扣前 SignatureParam 的 businessId/callerId/key/pin/domain/signature 任一为空即报参数错误 | SignatureValidator.check | 高 |

## 签名验证（Signature）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-005 | 签名规则：signature=MD5(callerId_businessId_pin_key) 转小写；查询/操作接口均验签，不匹配报 signature is error | ValidationUtil.checkSignature / JingBeanParamInterceptor.intercept | 高 |

## 风控拦截（Risk）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-006 | 风控放行：riskLevel 为空或=6（全部用户）直接放行不调风控 | RiskServiceImpl.checkJposRisk | 高 |
| BR-JPOS-007 | 风控黑名单：风控策略命中黑名单的用户拒绝；用户风控等级 > 豆池 riskLevel 也拒绝 | RiskServiceImpl.checkJposRisk | 高 |
| BR-JPOS-008 | 风控仅切发豆：两个发豆风控切面均只切 JingBeanJsfFacadeImpl.incomeBeans(@Order3)，扣减/查询不走风控；国内统一风控走 RiskServiceImpl，分场国际风控走 BR-068 BU 扩展链路 | JingBeanRiskInterceptor / JingBeanGeneralRiskInterceptor | 高 |
| BR-JPOS-009 | 风控降级：风控总开关 riskCacheIsStop 开启时直接放行；调风控异常吞异常按通过(true)处理记监控不阻断 | RiskServiceImpl.checkJposRisk | 高 |
| BR-JPOS-068 | 分场发豆风控扩展(国际场)：仅发豆切面，先按豆池 riskLevel 取风控策略，再按场(buId)路由到对应 BU 风控扩展(泰国/印尼/JD/YHD)判定；策略含 none 直接放行，命中该 riskLevel 的坏策略集合则拒(超出风控等级)；无匹配 BU 扩展时 getDefaultExtension() 返回 null，对 null 扩展调用 checkRisk 触发 NPE，被切面 catch(Exception) 转 SYSTEM_EXCEPTION(阻断，非放行)；TH 扩展在坏策略配置(generalRiskConfigMap[riskLevel])缺失时返回 FALSE 阻断；与 BR-006~009 国内风控为两套独立链路 | JingBeanGeneralRiskInterceptor.intercept / IncomeJfRiskAbility.checkRisk / IncomeJfDomainServiceImpl.checkRisk | 高 |

## 积分扣减/强扣（Consume）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-010 | 强扣账户数上限：强扣账户明细数 > 配置阈值 enforceConsumeAccountsLimit 时拒绝；阈值经 XmlConfig 门面读取，底层实为 DUCC 配置 duccJposBizConfig.enforceConsumeAccountsLimit | BeanConsumeBeansAdapterImpl.checkAccountsSizeLimit / XmlConfigUtil.getXmlConfig | 高 |
| BR-JPOS-061 | 扣减统一走多账户接口：新链路 consumeBeans/enforceConsumeBeans 一律委托台账 consumeAccountsBeans/enforceConsumeBeans，accountNo 先置空(台账全局校验)；仅 ALL 组且无 userAccounts 时补 accountNo | BeanConsumeBeansAdapterImpl.consumeBeans / .enforceConsumeBeans / .fillAccountNo | 高 |
| BR-JPOS-062 | 优先普通豆扣：priorNormalConsumeBeans/priorNormalEnforceConsumeBeans 委托台账先扣普通豆后扣营销豆、忽略年底过期（具体扣减顺序口径以 marketingbeans 台账为准） | JingBeanCommonRpcServiceImpl.priorNormalConsumeBeans / .priorNormalEnforceConsumeBeans | 高 |
| BR-JPOS-063 | 回滚委托：rollbackeBeans 按原始流水还原本次操作、rollbackAccountsBeans 按多账户回滚，均委托台账，本仓不落账 | JingBeanCommonRpcServiceImpl.rollbackeBeans / .rollbackAccountsBeans | 高 |

## 退款退豆（Refund，B 商城）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-011 | 退款尾差计算：剩余SKU=发放SKU−已扣SKU−本次退SKU；剩余=0 退"发放豆−已扣豆"全部尾差，剩余>0 按比例(发放豆×本次SKU÷发放SKU)向下取整保留两位小数，剩余<0 报应扣数量异常(1003) | RefundJingBeanJsfFacadeImpl.calculateOrderSkuRefund | 高 |
| BR-JPOS-012 | 退款防重：仅扣减模式(isConsume)按 pin+orderId+skuId Redis SETNX 加锁，同一用户同一订单退货同时只允许一笔；多 SKU 部分加锁失败主动释放已加的锁；执行完主动释放不硬锁 | RefundJingBeanJsfFacadeImpl.resubmitCheck / .releaseLock | 高 |
| BR-JPOS-013 | 退款幂等：传服务单号 refId 且扣减流水中已有同 refId(businessBill1) 时直接返回已扣减(1004)不重复扣 | RefundJingBeanJsfFacadeImpl.calculateOrderSkuRefund | 高 |
| BR-JPOS-014 | 发放流水唯一性：同 SKU+系统维度查 0 条发放→未发豆(1001)；>1 条→发豆异常(1002)不处理 | RefundJingBeanJsfFacadeImpl.queryConsumeOrderSkuRefundJingBeans | 高 |
| BR-JPOS-015 | 退款扣豆失败回滚标记：强扣失败/异常时整单 success=false 且实退置 0，由逆向方重试；成功或幂等(0004)实退=应退 | RefundJingBeanJsfFacadeImpl.enforceConsume | 高 |
| BR-JPOS-016 | 退款仅支持 BMALL 积分类型，其它报参数错误；B 商城查全品平台豆(accountGroup=ALL)，扫系统标识列表 bmallRefundSystem 逐个匹配 bill2 | RefundJingBeanJsfFacadeImpl.buildQueryOrderSkuRefundTransactionRequestDto / .buildBusinessBill2List | 高 |
| BR-JPOS-064 | 退款扣减bill2约定：发放流水 bill2=系统_orderId_skuId，扣减流水 bill2=refund_系统_orderId_skuId，按 pin+bill2 过滤匹配 | RefundJingBeanJsfFacadeImpl.buildBusinessBill2 / .filterTransaction | 高 |

## 逆向退豆查询（Reverse，售后已发豆查询）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-017 | 逆向已发豆累加口径：仅统计 businessId 在 reverseBusinessIds 白名单内且金额>0 的发放流水，按 SKU(bill2) 聚合 | JingBeanCommonRpcServiceImpl.reverseBeansQuery / .reverseBeansQueryForOrderId | 高 |
| BR-JPOS-018 | 逆向签名与账户：逆向场景由本系统用 reverseConfig 按 site 取 businessId/callerId/key 重算 MD5 小写签名、按豆池 accountRuleMd5 解析 accountNo | JingBeanCommonRpcServiceImpl.reverseBeansQuery / .getAccountNo | 高 |
| BR-JPOS-019 | 逆向积分类型推断：param.pointsType=1 时强制必填 pointsType/tenantId，否则未传 tenantId 默认 1024、未传 pointsType 按 site 经枚举反查查不到报错 | JingBeanReverseJsfFacadeImpl.getOrderBeansForReverse / PointsTypeToSiteEnum.valueOfFromSite | 高 |

## 多租户/多站点路由（Tenant Routing）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-020 | 华冠卡号路由：发豆查不到卡号可自动生成、扣减/查询查不到则报错(00010/参数非法)，下游用 cardNo 写 extMap；流水返回时再换回原 pin | JingBeanCommonRpcServiceImpl.setCardNo / .preTransactionBeans / .processPagingResult | 高 |
| BR-JPOS-032 | 租户默认值：param.pointsType=1 时强制必填 tenantId/pointsType，否则未传 tenantId 默认 1024 | JingBeanParamInterceptor.checkTenantIdAndPointsType | 高 |
| BR-JPOS-033 | 积分类型按站点推断：未传 pointsType 时按 site 经枚举反查，查不到报错 | JingBeanParamInterceptor.checkTenantIdAndPointsType / PointsTypeToSiteEnum.valueOfFromSite | 高 |
| BR-JPOS-047 | accountNo 默认路由：无扩展实现时 accountNo=pointsType_tenantId（tenantId 为空则取 pointsType） | AccountNoAbility.getDefaultExtension | 高 |
| BR-JPOS-065 | CFB 店铺校验：积分类型为 JD_CFB 时 extMap.shopId 必填，缺失报 shopId is null or error（操作与明细查询均校验） | JingBeanParamInterceptor.checkShopId4jPeasRequest / .checkShopId4DetailRequest | 高 |
| BR-JPOS-069 | 账号 pin 换绑：changePin 要求 oldPin/newPin/desc/pointsType/transactionCode 必填且 newPin≠oldPin，否则参数非法；通过后委托下游字典服务执行换绑 | BeanPinDictJsfFacadeImpl.changePin / BeanPinDictService.changePin | 高 |

## 京豆抵扣规则查询（Deduction Rule）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-034 | 抵扣规则渠道兜底：渠道不存在→用 channelId=-1 兜底规则；渠道存在但规则为空→也回退 -1 兜底；异常返回空 | BeanDeductionRuleQueryApiImpl.queryRule / .queryDeductionRule | 高 |
| BR-JPOS-035 | 抵扣渠道关闭：渠道 status=0 直接返回空规则列表 | BeanDeductionRuleQueryApiImpl.queryRule / .queryDeductionRule | 高 |
| BR-JPOS-036 | 抵扣站点归一：一期产品要求 site 统一按枚举转换为积分类型(国内京豆=0) | BeanDeductionRuleQueryApiImpl.queryRule / PointsTypeToSiteEnum.valueOfFromSite | 高 |
| BR-JPOS-037 | 抵扣规则分类：按 ruleType=0(类目黑名单 blacklistRule，按表达式去重)/1(常规 commonRule) 拆分返回 | BeanDeductionRuleQueryApiImpl.getAllRuleMap | 高 |
| BR-JPOS-066 | 抵扣三接口未实现：queryUserPinRuleDetail/queryRuleList/queryUserRuleList 仅记业务告警返回 null，未承接 | BeanDeductionRuleQueryApiImpl.queryUserPinRuleDetail / .queryRuleList / .queryUserRuleList | 高 |

## JOS 宙斯开放平台（JOS Open）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-027 | JOS 授权：按授权账号 pin+pointsType 取 DUCC 豆池授权配置，配置缺失或 businessId 不匹配则无权限拒绝 | PointsJosJsfFacadeImpl.checkPermissions / DuccJposBizConfig.getJos*BusinessConfigWithPin | 高 |
| BR-JPOS-028 | JOS 操作用户：入参 pin 为授权账号、userPin 为真正操作用户；下游发/扣 pin 用 userPin，签名按 callerId_businessId_userPin_key 系统重算 | PointsJosJsfFacadeImpl.checkSignature / .covertJPeasRequest | 高 |
| BR-JPOS-029 | JOS 写操作校验：金额非空且 ≥0、sn 必填、userVisibleInfo 语言键必须属于合法 BU 语言集合 | PointsJosJsfFacadeImpl.checkOperateInfo / .checkUserVisibleInfo | 高 |

## 流水查询（Transaction）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-041 | 收入类流水 memo 模板解析：仅 NORMAL_INCOME 单笔流水按 SPEL 用 amount/subDetailNum/businessBill1 渲染 memo，解析失败忽略（在单流水查询 queryTransDetail 中处理，detailBeans 分页查询直接透传不渲染） | JingBeanJsfFacadeImpl.queryTransDetail（SPELParser.parseExpression） | 高 |
| BR-JPOS-058 | 汇总流水权限：collectTransactionDetail 强制 isBusinessId="1"（businessId 权限校验用） | JingBeanJsfFacadeImpl.collectTransactionDetail | 高 |

## 互动营销奖励（Interactive）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-042 | 互动系统验签：互动平台从 ext 取 pointsType/callerId/businessId/key/site/tenantId 等(任一缺失报错)，系统按 callerId_businessId_pin_key 重算签名；发奖=发豆、回收=扣减 | InteractiveMarketingOpenRewardServiceImpl.paramBaseConvert / .getReward / .rollBackReward | 高 |
| BR-JPOS-043 | 互动结果码归一：下游 0000(成功)/0004(幂等)均向互动方返回 0；回收金额从 ext.amount 取 | InteractiveMarketingOpenRewardServiceImpl.convertIncomeResult / .convertRollbackResult | 高 |

## 下游委托公共规则（Downstream Delegate）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-044 | 幂等返回不告警：下游返回 REPEAT(0004 幂等) 时不打失败日志、不计失败监控（视为成功幂等） | JingBeanCommonRpcServiceImpl.incomeBeans / .consumeBeans | 高 |
| BR-JPOS-045 | bill1 缺省填充：未传 businessBill1 时用 sn 唯一号填充作为下游业务单号 | GeneralJingBeanJsfRpcServiceImpl（jingBeanRequest.setBusinessBill1=sn） | 高 |

## 余额查询（Balance）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-048 | 余额卡号缺省：余额查询卡号不存在直接返回 0（成功码）不报错；明细/流水查询卡号不存在则报参数非法 | JingBeanCommonRpcServiceImpl.preDetailBalanceBeans / .preResetDetailBeansCardNo / .preTransactionBeans | 高 |

## 积分使用规则管理（Use Rule，委托京豆 ERP）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-049 | 使用规则创建唯一性：同 buId 下规则名重复时拒绝（豌豆名称重复/此类型豌豆已存在,无需创建） | UseRuleDetailServiceRpcImpl.checkCreateRuleParam / .checkCreateRuleExit | 高 |
| BR-JPOS-050 | 使用规则状态单向：已 ENABLE 的使用规则不允许改回 DISABLE | UseRuleDetailServiceRpcImpl.checkUpdateRuleParam | 高 |
| BR-JPOS-051 | 平台场禁建规则豆：平台场 buId 只能建 ALL 类型，非 ALL 报"平台场不允许创建规则豆" | UseRuleDetailServiceRpcImpl.checkCreateRuleParam | 高 |
| BR-JPOS-052 | 使用规则维度约束：规则名≤20 字、描述≤200 字、各维度列表(品牌/三级类目/公司)≤10 个 | UseRuleDetailServiceRpcImpl.checkCreateRuleParam / .checkAccountGroupAndRule | 高 |

## 冻结/冻结使用（Freeze）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-039 | 冻结使用校验：useType 必填且必须属于 FREEZE_SUPPORT_USE_TYPE 集合，originTransCode(原流水)必填，否则参数非法 | FreezeValidator.validateFreezeUse | 高 |

## 过期查询（Expire Query）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-056 | 过期查询降级：DUCC expireIsStop 开启时预估过期豆直接返回 0（接口降级），否则委托过期系统查询 | JingBeanExpireQueryJsfFacadeImpl.queryUserBeanExpireDetail / DuccJposBizConfig.isExpireIsStop | 高 |

## 豆池/活动规则管理（Activity Rule）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JPOS-038 | 活动规则批量查询上限：queryActivityRuleList >25 条返回数量超限错误 | ActivityRuleJsfFacadeImpl.queryActivityRuleList | 高 |
| BR-JPOS-057 | 活动规则缓存：Guava 本地缓存 + Redis 二级缓存，更新/改状态时主动删 Redis；ruleCacheIsStop 开启时直查 DB，缓存异常重试一次后置空 | ActivityRuleServiceImpl.getActivityRuleByBusinessId / .updateByBusinessId / .updateStatusByBusinessId | 高 |
| BR-JPOS-067 | 豆池追加：append 失败抛运行时异常，不静默吞错 | JingBeanPoolJsfRPCImpl.append | 中 |

---

## AOP 拦截器执行顺序（旧链路 JingBeanJsfFacadeImpl）

```
Order(1) 参数/签名校验   JingBeanParamInterceptor
  → Order(2) 真实 pin/规则解析(accountNo)   JingBeanRealPinInterceptor / JingBeanRuleInterceptor
  → Order(3) 风控（仅 incomeBeans）   JingBeanRiskInterceptor / JingBeanGeneralRiskInterceptor
```

> 本顺序决定校验先于路由、路由先于风控。验证：四类切面均 @Around 切 JingBeanJsfFacadeImpl，风控仅切 incomeBeans。
