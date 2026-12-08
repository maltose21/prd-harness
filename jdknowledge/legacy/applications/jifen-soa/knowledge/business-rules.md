# jifen-soa 业务规则（权威正文）

> 本文件为 BR 权威副本。domains/finance 只保留注册表/索引指向此处。
> 来源：core/income.md（发放主体段）+ core/consume.md（扩展校验/逆向查询段）+ core/activity.md（全部）。
> 锚点仅记 ClassName.method（已对代码验证，去行号）；技术标识仅供内部验证，不进 PRD。CONST-xxx 为跨层注册表索引（正文在 domains/finance/constitution.md）。

## 归属说明（按矩阵 §2 拆分）

- core/income.md：发放主体（风控/前置校验/业务方隔离/门面/交易号/MQ 编排/用户群体）→ jifen-soa；台账发放事务段（豆池超发/条数上限/有效期设定/DB 升级补偿）→ marketingbeans（BR-INC-006/007/008/012）。
- core/consume.md：扩展校验（BR-CSM-001）+ 逆向京豆查询门面（BR-CSM-015）→ jifen-soa；实际扣减/回滚/冲销/CN5 → marketingbeans。
- core/activity.md：整体 → jifen-soa（BR-ACT-001~017）。

---

## 京豆发放（Income）— jifen-soa 主体

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-INC-001 | 发放前风控校验：仅京东扩展真正调集团风控平台。全局开关 riskIsStop=true 直接放行；活动 riskLevel=6 或 null 不调平台直接放行；1/2/3 映射阈值 0d（最严）、4=1d、5=5d，仅 riskIsStop=false 且 level∈[1,5] 时比对用户风险分（userRiskValue>阈值则拒绝）。北汽扩展直接放行；默认扩展直接放行。注：枚举中 6 本身映射 10d，但代码在调平台前先拦截 6/null。 | JdIncomeJfRiskExtensionExt.risk / BqIncomeJfRiskExtensionExt.risk / DefaultIncomeJfRiskExtensionImpl.risk / RiskValueTransformEnum | 高 |
| BR-INC-002 | 发放前置校验：活动规则存在 →（仅 isMarketing=1 且 minJingBeanNums 已配且 amount<min 时）营销豆最小发放量拒绝 →（仅 issueThresholdNumber≠0 且 amount>阈值时）单次上限拒绝 → 活动状态=ONGOING → 在有效期内 → 站点匹配（受 isCheckSiteWithBusinessIMatchSwitch 控制可降级）。回填 ruleId/riskLevel/businessId 等。 | DefaultIncomeJfCheckExtensionImpl.check | 高 |
| BR-INC-003 | 业务方扩展点隔离：京东（调集团风控+海外校验）、华冠（门面层按 pointsType 命中即 ForwardJsfDomainService 转发到独立积分服务，早返回跳出主站）、北汽（风控直接放行，门面直连 GeneralService incomeBeans(req,2)，无 CommonService 中间层）。 | JingBeanJsfFacadeImpl.incomeBeans / ForwardJsfDomainServiceImpl.forwardJsfIncomeBeans | 高 |
| BR-INC-004 | 发放门面入口：JD path 门面→华冠转发拦截+PointsTypeToSiteEnum 站点转换→JingBeanCommonService.incomeBeans；BQ path 门面直连 GeneralService(req,2)；另有 JingBeanCommonRpcService 平行编排，依次 check→verifyUserGroup→risk 后走 jingBeanRpcManagerService.award。非"统一固定 6 层"。 | JingBeanCommonRpcServiceImpl.incomeBeans | 高 |
| BR-INC-005 | 交易号 transactionCode = callerId_"_"_businessId_"_"_sn，未显式传入时按此惰性拼接；SN 由调用方传入；同 callerId+businessId+sn 全局唯一防重。 | JPeasEntity.getTransactionCode | 高 |
| BR-INC-009 | 风控服务异常时放行（不阻断发放）+ Profiler.functionError + error 日志。此为京东扩展专属（仅它调外部平台）；北汽/默认扩展不调平台，无"异常放行"语义，恒放行。 | JdIncomeJfRiskExtensionExt.risk | 高 |
| BR-INC-010 | 发放三类 MQ 触发点不同：①财务台账=发放成功后近似每笔（isAccountIsStop/isAccountMqIsStop 可降级直落库）；②消息精灵=独立定时任务 AwardMessageJob 轮询，仅命中 secondBusinessId 白名单 awardMessageSecondBusinessIdMap 活动推送（sendJoyMq），处理后删任务；③豆池比对 MQ=超发/缓存扣减异常等失败路径，同 businessId 10s 去重，落点在 marketingbeans（见 BR-INC-006）。 | AwardMessageJobImpl.singleHandle | 中 |
| BR-INC-011 | 用户群体校验（风控之前独立扩展点）：京东扩展仅当活动 limitOverSeasRegistered=1 时查用户聚合服务，命中海外注册标签(OVERSEAS_REGISTERED_ONE)则拒绝；独立降级开关 isVerifyOverSeasRegisteredIsStop=true 整体跳过；服务异常放行。默认/北汽直接放行。 | JdIncomeJfVerifyUserGroupExtensionExt.verifyUserGroup | 高 |

### 发放主流程（jifen-soa 编排）
```
外部 JSF 门面发起
  → 华冠：按 pointsType 转发独立积分服务，早返回
  → 入参校验（callerId/businessId/key/pin/orgId/签名/amount>0/sn 非空）
  → 前置校验（IncomeJfCheck，6 项）
  → 一二级业务 ID 回填
  → 用户群体校验（海外注册，仅京东扩展 limitOverSeasRegistered=1）
  → 风控（IncomeJfRisk，仅京东扩展调平台）
  → award（marketingbeans 执行）
  → 成功 → 返回交易号/创建时间/豆池余额
```

---

## 京豆消费（Consume）— jifen-soa 扩展校验 + 逆向查询

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-CSM-001 | 消费前置校验：活动规则存在 → 状态=ONGOING → 在有效期内 → 站点匹配（受 isCheckSiteWithBusinessIMatchSwitch 控制可降级）；通过则回填 top/secondBusinessId。 | DefaultConsumeJfCheckExtensionImpl.check | 高 |
| BR-CSM-015 | 逆向京豆查询：facade 暴露 ①queryOrderBeans(JingBeanReverseRequest)——按订单查 SKU 维度发/扣豆合计 + SKU×豆池二维明细，按 transactionType 过滤（ALL=全部、ONLY_SEND=amount≥0、ONLY_REDUCE=amount<0、null=兼容旧接口取 amount≥0），且仅统计返利/购物豆池白名单(getAllReverseBusinessIdList，从返利活动+关联豆池动态聚合，缓存)内流水，并要求 businessBill2(skuId)为数值；②queryExpireMarketingBeansForReverse——取消订单前查子单关联营销豆已过期/即将过期量，底层调 marketingbeans reverseMarketingExpiresBeansDetail，错误码映射 0006/0014/0026/0027/1000。 | JingBeanReverseGeneralServiceImpl.reverseBeansQueryForOrderId / ReverseBeansQueryServiceImpl.queryExpireMarketingBeansForReverse | 高 |

> BR-CSM-002（强制 vs 普通消费扣减差异）前置半段在 jifen-soa 扩展点，权威正文归 marketingbeans（扣减主体）；jifen-soa 侧前置语义由 BR-CSM-001 覆盖。

---

## 活动与营销（Activity）— jifen-soa 整体

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ACT-001 | 活动规则是发放/消费核心配置，通过 jingBeanId 关联（getActivityRuleByBusinessId 传入实为 jingBeanId，无独立 businessId 字段）。字段：activity(状态/有效期)、jingBean(callerId/top/secondBusinessId/key/jingBeanId)、isMarketing、issueThresholdNumber(=0 不限)、minJingBeanNums、marketingEffectiveDays、riskLevel、site、relationBeanPoolId/Key、activityPurpose、businessType、limitOverSeasRegistered、permissions。 | ActivityRuleServiceImpl.getActivityRuleByBusinessId | 高 |
| BR-ACT-002 | 两级缓存：Guava 本地 2 分钟(ACTIVITY_RULE_CACHE) + Redis/jimdb 24 小时；updateActivityRuleForJingBean/updateActivityRule/insertActivityRuleCache 均写 Redis；本地最多滞后 2 分钟。降级开关 activityRuleCacheIsStop：开则 load() 改走 Redis 缓存(getActivityRuleCache)而非直查库。 | ActivityRuleServiceImpl.ruleCache / getActivityRuleCache | 高 |
| BR-ACT-003 | 接口白名单：白名单活动跳过"备案查询+应用名比对+预警"。白名单 Guava 10 分钟/Redis 2 小时缓存非实时。interfaceMonitorIsStop 优先级最高，开则整个 Filter 直接透传。 | JingBeanProviderFilter.invoke | 高 |
| BR-ACT-004 | 调用来源监控：从 rpcContext 取 appName 与备案 domain 比对，不一致且当天未报警则写一条预警入库(insertWithCache，依赖后台查询，不直接通知)；受 interfaceMonitorIsStop 控制；JD/BQ 各有独立 Filter。与 BR-ACT-013 收支预警是不同实体。 | JingBeanProviderFilter.saveWarn / isHaveWarn | 高 |
| BR-ACT-005 | POP 充值（secondBusinessId=10118 商家充值/10128 供应商充值）须由合法 POP appName 发起，否则返非法调用；命中即 return 不进白名单流程。JD 合法 6 个(pop-bean/pop-bean-man/incubation.market.soa.pop + jdos_ 前缀三个)，BQ 仅 3 个（无 jdos_ 前缀）。 | JingBeanProviderFilter.isChargeBusiness / isPop | 高 |
| BR-ACT-006 | 积分兑换 exchangeNew：开关 isExchangeIsStop → 客户验证 → 签名校验 → 比例校验(integral/jpeas 精确4位四舍五入==exchangeRatio) → 按客户取业务号→活动规则(ONGOING+有效期) → award → 仅成功(SUCCESS)才写兑换记录 insert。旧 exchange() 已整体注释。 | ExchangeJpeasServiceImpl.exchangeNew / awardExchangeJingbean | 高 |
| BR-ACT-007 | 京豆文案：降级开关 isBeanCopywriterStop 返回默认；按余额(0/非0)互斥剔除(getNewListByType 把 balanceType==当前余额状态的规则移除)，逐条 judge 命中第一条即返回；金额(飘带 amount 与资产 assetAmount 两处)>99999(CopyWriterConstants.JINGBEAN_NUMS) 显示 99999+。属性类型 EBeanCopywriterType 共 20 值（全量3档/未领取返豆3档/账户变动6档/过期4档/首购/广义新/老）。缓存 Guava 30 秒(JING_BEAN_COPYWRITER_CACHE=1*30)/Redis 2 分钟(60*2)。 | BeanCopywriterServiceImpl.queryJdHomeCopywriter / getNewListByType | 高 |
| BR-ACT-008 | 收支异常预警查询：分页查库无缓存，按 pin/businessId/ruleType/beanNum/created 等筛选(created 单时间点)，供后台用；totalPage = totalItem/pageSize+1。 | JingBeanWarnServiceImpl.queryForList | 高 |
| BR-ACT-009 | interfaceMonitorIsStop=true 时整个 ProviderFilter 直接透传放行——POP 充值校验(10118/10128)在该开关判断之后执行，故开关开启时 POP 充值校验同样被跳过（JD/BQ filter 均先判开关再判 isChargeBusiness）。 | JingBeanProviderFilter.invoke | 高 |
| BR-ACT-010 | JD 与 BQ ProviderFilter 合法 POP appName 列表不同：JD 6 个(含 jdos_ 前缀)，BQ 3 个(pop-bean/pop-bean-man/incubation.market.soa.pop)。同 10118/10128 业务 BQ 可能拒绝 JD 允许的调用方。 | JingBeanProviderFilter.isPop | 高 |
| BR-ACT-011 | 积分兑换 exchangeNew 无幂等保护（无防重查询、无分布式锁），相同 clientId+businessId 重复调用会重复发豆并写多条记录（queryStatus 仅查询无锁）。 | ExchangeJpeasServiceImpl.exchangeNew | 高 |
| BR-ACT-012 ➕ | 活动费用归属：按一/二/三级部门维度记录费用归属(实体含 firstDeptId/secondDeptId/thirdDeptId/costRatio 字段)，批量插入逐条 insert，对每条强制覆写 activityId，无单条 update，无 costRatio 合计=100% 校验；配置变更全删按 activityId(deleteByActivityId)再批量插入(batchInsertActivityCostBelong)。注：本仓只见 DAO 层 deleteByActivityId，删后批插的编排调用点未在 jifen-soa 内定位，待验证。 | ActivityCostBelongServiceImpl.batchInsertActivityCostBelong / deleteByActivityId | 中 |
| BR-ACT-013 ➕ | 收支预警写入：财务明细消费时按 businessId 触发 4 类阈值检测，开关 checkIncomeExpendWarnIsStop=false 才执行——单笔收入/单笔支出(amount≥配置阈值)即写预警；多天收入/支出(滚动 N 天累计≥阈值)写预警，落库 BeanIncomeExpendWarn。配置 checkPinIncomeExpendConfig 形如 businessId-ruleType→阈值-天数。读侧见 BR-ACT-008。 | FinanceDetailMessageJobImpl.checkPinIncomeExpend | 高 |
| BR-ACT-014 ➕ | 普通豆年底过期量计算（编排侧，两套口径，入口均先过 ExpireJfCheck 扩展点校验，失败抛异常）：①实时口径 getPinExpireCountRealTime 从 jimdb 取去年底余额 lyb_[年]_[pin]，余额为 null 且非1月返 0、1月则由前年底余额推算，余额≤0 返 0，否则 过期数=去年底余额+截止上月底总支出+当月支出（支出为负值，相当于扣减），无降级开关、无负值归零；②离线口径 getPinExpireCount 从 HBase jpos_transaction_detail 按月 key 聚合 (今年之前所有 income 之和 − 今天前所有 expand 之和)，结果<0 归 0，降级开关 expireIsStop=true 时返回 -1（仅离线口径有此开关）。 | JingBeanExpireGeneralServiceImpl.getPinExpireCountRealTime / getPinExpireCount | 中 |
| BR-ACT-015 ➕ | 财务台账 MQ 消费幂等：按 pin_transactionCode 用 jimdb incr 去重(>1 跳过)，beanNum 正负判收支并取活动规则；businessId=16863(压测豆池)直接忽略不入统计。 | FinanceAccountMqListener.onMessage | 高 |
| BR-ACT-016 ➕ | 收支日统计去重锁：先按 pin 取一级锁(jimdb incr，结果≠1 视为已锁直接返回，且计数>20 时强删兜底)，再按 pin_transactionCode 二级幂等键(get 为空才处理)，未重复才聚合当日 income/expend 并把 businessId 累加进当天 businessIds 集合、计算用户天业务数据、触发收支预警检测；finally 释放 pin 锁。按 pin/businessId 维度去重累加，无 SKU 维度。 | FinanceDetailMessageJobImpl.singleHandle | 高 |
| BR-ACT-017 ➕ | 扣豆失败回滚重试任务：扫描 INIT 状态任务每页 1000 条多线程处理，单条先校验参数(context/pin/times/status 非空)否则置 Failed；失败次数≥5(MAX_TIMES)置 Failed 不再重试；否则调 rollbackeBeans 回滚，返回 SUCCESS 或"已回滚"码置 SUCCESS、其余保留状态供下轮重试，每次 times+1。即至多重试 5 次的最终性写。 | RollbackJpeasTaskJobImpl.singleHandle | 高 |
