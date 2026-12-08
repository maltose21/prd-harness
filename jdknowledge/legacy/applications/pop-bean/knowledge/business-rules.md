# pop-bean 业务规则（代码真相正文）

> 本文件为 BR 权威副本，逐条对 `~/jd-repos/pop-bean` 源码验证（2026-06-29 重建）。domains/finance 只保留注册表/索引指向此处。
> 锚点列只写 `ClassName.method`（不写行号，行号随代码漂移）。置信度：高=读过代码确定；中=部分代码推断；待验证=未能确认。保留历史溯源标记 [代码验证]/[PM口述]。
> 核心实现仓位：manager 层实际在 `pop-market-center-manager-incubation`（不是 `-manager`）。

## 归属说明

- core/pop-bean.md → pop-bean（计划/账户/发放/回收/服务费）。
- **BR-POP-010（接入备案 BeanAccessApplication 授权闸门）权威正文归 pop-bean-man**（接入审批状态 SoT）；pop-bean 作为消费方在建计划/发放时引用其做校验（见 BeanPlanWriteServiceImpl.isMatchApplication / BeanManagerImpl.getApplication）。

---

## POP 商家京豆（Pop-Bean）

| ID | 规则（业务语言，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-POP-001 | 建计划前置校验：商家须先开通京豆账户（getValidBeanAccount，关闭态报错）；校验账户余额足以覆盖 `计划预算 budgetNum + 服务费预算 serviceMoneyBudget`。**直发(DIRECT)/中转(TRANSFER) 计划只能用主账户(充值)余额**（总预算 > 主账户 mainNum 即报 BEAN_PLAN_ADD_WARN）；普通/含费计划可用主+副总额(totalNum)，但**服务费预算必须 ≤ 主账户 mainNum**（否则 BEAN_PLAN_ADD_SERVICE_WARN）。校验通过后 costAccBeanNum 扣减账户、setFreezeNum 冻结。 | BeanPlanManagerImpl.addBeanPlan | 高 [代码验证] |
| BR-POP-002 | 发放必须挂在发放计划(BeanPlan)上；**计划创建即生效（状态置 OPEN=0），无计划级审核流程**。BeanPlanStatus 枚举：OPEN=0(正常)/CLOSE=1(关闭)/CANCEL=2(取消)/STOP=6(暂停)，状态码非连续。走 OA 审批的是"商家接入备案 BeanAccessApplication"，与发放计划无关。 | BeanPlanManagerImpl.addBeanPlan / BeanPlanStatus | 高 [代码验证] |
| BR-POP-003 | 计划风控等级 `pinRiskLevel` 当前用新枚举 **BeanPlanRiskLevel 11~16**（11=none1 最严 → 16=risk2 最宽松）。映射 RiskValueTransformEnum：11/12/13→0d、14→1d、15→5d、16→10d。发放时**仅当全局开关 `beanConsumerRisk` 非空才调风控服务取用户风险分**，规则为 `用户风险分 > 计划映射阈值 → 拒发(BEAN_PLAN_SEND_RISK_PIN)`。**直接放行不查风控的三种情况：pinRiskLevel 为 null、== HIGH_RISK(10)、== RISK2(16)**；风控接口异常时也默认放行(return true)。旧枚举 < 11（0/5 LOW/MEDIUM）**被禁止**：触发 businessAlarm 并拒发(return false)。建计划时另有上限校验：`pinRiskLevel > 备案 riskType → BEAN_PLAN_RISK_LIMIT`。 | BeanGatewayServiceImpl.verifyUserRiskValue / BeanPlanWriteServiceImpl.buildBeanPlanPO | 高 [代码验证] |
| BR-POP-004 | API 读写分离：写走 BeanWriteService / BeanPlanWriteService / BeanAccountWriteService / BeanRecoverPlanWriteService，读走对应 RetrieveService。网关入口 BeanWriteServiceImpl 统一在调用前给 ClientInfo 注入 `ignoreAuth=1` 头。 | BeanWriteServiceImpl / BeanRetrieveService | 高 [代码验证] |
| BR-POP-005 | 发放路径默认 **ignoreAuth=1（网关写死注入），不校验调用 pin 的商家操作权限**；仅校验：账户状态非关闭(validateBeanAccount)、计划可发(validatePlanForSendBean：未关闭/暂停/在期)、直发计划 venderPin 非空、频控、单笔上限(计划 sendLimit)、redis setnx 防重。**不校验账户余额**（已在建计划时冻结），发放只扣减计划预算缓存(decrBudgetNumCache)，返回 <0 即回滚预算+回滚次数并抛 BEAN_PLAN_NOT_ENOUGH。 | BeanManagerImpl.sendBeanByPin / BeanAccountManagerImpl.validateBeanAccount / BeanValidate.validatePlanForSendBean / BeanPlanManagerImpl.decrBudgetNumCache | 高 [代码验证] |
| BR-POP-006 | 异常发放回收：回收 = 对用户账户**同步**强制扣豆（beanGatewayService.consumeBeans → jingBeanJsfFacade.consumeBeans），扣豆失败立即抛 BEAN_RECOVER_ERROR（不入 MQ、不补偿）；**扣豆成功后才发 recoverPre MQ，且 MQ 只用于补记回收明细**。与发放的"异步入账"方向相反：回收主体动作同步、明细异步。入口同样有 setnx 防重（venderId/planId/pin/key）。 | BeanRecoverManagerImpl.recover | 高 [代码验证] |
| BR-POP-007 | 含服务费计划(FEE type=2)建计划时按 `serviceMoneyBudget` 预算并冻结**主账户**额度（serviceMainNum=serviceMoneyBudget，回收豆不可付服务费）。**服务费金额无系统自动费率，由预算/调用方决定**。实际"收取"链路：定时任务扫描需收费计划 → 经采销部门链路 `venderId→popDeptId→cxDeptId→businessId→buBusinessId` 求出事业部京豆池，把商家京豆 transferPopBeans 转移到 `JD_{buBusinessId}` 池；自提柜场景(businessId>0)直接转指定池并用 `chargeFee+planId` setnx 防重。对外独立 chargeServiceFees 接口已 @Deprecated。 | BeanManagerImpl.chargeServiceFee / BeanTaskJob.chargeFee / BeanPlanManagerImpl.addBeanPlan | 高 [代码验证] |
| BR-POP-008 | 京豆给用户入账经 BeanGatewayServiceImpl.incomeUserBean → **JingBeanJsfFacade.incomeBeans**（下游 JPOS/jifen-soa；返回码 0000 或 0004 视为成功）。入账时机受全局开关 `beanSendWay` 控制：**空(默认)→异步**；非空→同步当场入账。异步链路为**两级消费者**：sendPre 发 MQ → `BeanMessagePreConsumer.recount`（在此做主/副账户拆分）→ 再发 MQ → `BeanMessageConsumer` → `processSendBeanMessage(asyn=true)`（此处 recount 直接 return，不再拆分）→ sendUserBean 入账。发 MQ 失败：SendBean 重载会重试 3 次（共用同一 message.id 防重）后回滚预算。 | BeanGatewayServiceImpl.incomeUserBean / BeanMessagePreConsumer.recount / BeanManagerImpl.processSendBeanMessage | 高 [代码验证] |
| BR-POP-009 | 计划类型 BeanPlanType 共 5 型：COMMON(1)/FEE(2)/DIRECT(3)/LOOP(8 回收)/TRANSFER(9 中转)；枚举另含对老 type(1/3/4/5/6/7) 的归一映射(convertToNewType)。资金来源：**DIRECT(3)、TRANSFER(9) 只能用主账户(充值)**，COMMON/FEE 可用主+副总额。 | BeanPlanType / BeanPlanManagerImpl.addBeanPlan | 高 [代码验证] |
| BR-POP-011 | 主/副账户机制：副账户=回收回流豆，主账户=充值豆。建计划 recountBeanNum 优先占用副账户余额(非直发计划)，服务费部分恒走主账户。发放拆分 recountMainSub **优先扣副账户**：副账户够则全走副(subNum)，副账户不足则副扣到 0、余量走主(mainNum)，按计划 budgetSubNum/budgetMainNum 缓存键(b_p_b_s_n_/b_p_b_m_n_)记账，明细记 mainNum/subNum。**回收回流的京豆不能用于支付服务费**。 | BeanMessagePreConsumer.recountMainSub / BeanPlanManagerImpl.recountBeanNum | 高 [代码验证] |
| BR-POP-012 | 发放频控与防重：按计划 sendRule 取限制类型——EVERYDAY_TIMES(每人每天)/EVERYACTIVITY_TIMES(每人活动内)，redis incr 计数超过 sendTimes 即拒(BEAN_PLAN_SEND_LIMIT_DAILY/ACTIVITY)；单笔上限取计划 sendLimit；redis setnx(planId,pin,key) 防重复发放。任一发放失败回滚预算缓存 + 回滚次数计数(backSendTimeLimit)。 | BeanManagerImpl.checkSendTimeLimit / BeanManagerImpl.sendBeanByPin | 高 [代码验证] |
| BR-POP-013 | 营销豆/普通豆分流**不由请求参数决定，由系统配置判定**：`AppServiceImpl.isOpenMarketingBean(accountType, accountCode)` 综合判断 app 白名单(marketAppWhiteList 命中本 appName)+商家白名单(`accountCode:accountType`)+总开关 `marketingBeanSwitch==1`+灰度 `limitPercent` 切量。命中→走营销豆：取计划 marketingEffectiveDays（为空则用 PopBeanConfig 默认 180 天），并在 addBeanPlan 事务内 createPlanMarketingPool 建计划豆池（营销豆按到期日）；未命中→marketingEffectiveDays 置 0 走普通豆。 | AppServiceImpl.isOpenMarketingBean / BeanPlanWriteServiceImpl.buildBeanPlanPO / BeanPlanManagerImpl.addBeanPlan | 高 [代码验证] |
| BR-POP-014 | 建计划必须匹配备案授权(非白名单 app)：isMatchApplication 校验备案 `application.planType` 字符串包含所建 planType——DIRECT 需 `isDirectPlan==1`、FEE 需 `isServicePlan==1`、COMMON/TRANSFER/LOOP 需 planType 含对应值，否则 BEAN_PLAN_SRC_ERROR；并把备案 sendLimit/srcCode 回填计划。白名单 app(validateInWhiteList) 绕过备案、走固定 srcCode，且**中转计划仅 GAME 渠道可建**。 | BeanPlanWriteServiceImpl.isMatchApplication / BeanPlanWriteServiceImpl.buildBeanPlanPO | 高 [代码验证] |
| BR-POP-015 | 账户类型按 accountId 区间识别（决定查谁的店铺信息）：**isSellerId = id < 110000000000（POP 商家）**；**isSupplierId = 110000000000 ≤ id < 120000000000（供应商）**；**isBrandId = id ≥ 120000000000（品牌商）**。入账前据此取 shopName（商家查 Vender、供应商查 venderByPin、品牌商固定"品牌商"），命中不到则 BEAN_ACC_ID_NOT_ACCOUNT_ID。 | BeanManagerImpl.isSellerId / isSupplierId / isBrandId / getShopName | 高 [代码验证] |
| BR-POP-016 | 入账幂等键为确定性键，无幂等漏洞：下游入账 SN = `账户来源前缀("m"/"s") + message.id`（主副两腿各一笔、各自幂等）；processSendBeanMessage 先用 BEAN_SEND_MESSAGE_KEY(message.id) 判重(exists 直接 return)；异步重试复用同一 message.id。**入账失败则 message 落库 BeanSendMqPO，由 work 定时任务重试发豆**（work 在 jingbean-data-work 仓）。 | BeanGatewayServiceImpl.incomeUserBean / BeanManagerImpl.processSendBeanMessage | 高 [代码验证] |
| BR-POP-017 | 计划清算(定时)：计划关闭/到期后 clearBeanPlan **前置硬条件——该计划发放 MQ 必须全部消费完**（redis 集合 BEAN_SEND_MQ_SET scard==0），否则判为"永远不会清算成功"，发邮件告警并跳过本次清算；清算时重跑最近 disDay 天日发放统计，FEE 计划把服务费补记到日消耗表(recordServiceCostDaily)，最后 clearBeanPlan 释放主/副预算缓存键。 | BeanTaskJob.clearBeanPlan / BeanPlanManagerImpl.clearBeanPlan | 高 [代码验证] |
| BR-POP-018 | 自动收服务费(定时)：chargeFee 扫描 listNeedChargeFeeFeeBeanPlan，对已关闭(status==1)且 modified<endTime 的计划调 chargeFee 收取，成功(返回 1/2)后顺带清算(clearBeanPlanById)，失败发邮件；未关闭的则直接 processSendBeanMessage 同步收费。 | BeanTaskJob.chargeFee | 高 [代码验证] |
| BR-POP-019 | 充值重试(定时)：doCharge 扫描历史失败充值流水(getChargsBeanLogs)，解析 ext 中 chargePO 重放 rechargeBeanAccount，异常发工程师邮件。商家账户充值类型 BeanAccChargeType：RECHARGE=1(充值订单)/CONVERSION=2(兑换订单)，流水 BeanAccountFlowRecord。 | BeanChargeJob.doCharge / BeanAccountManagerImpl.rechargeBeanAccount | 高 [代码验证] |
| BR-POP-020 | 计划追加预算 appendBudgetNum：对已存在计划追加 budgetNum（不含服务费），按计划类型选资金来源——**非普通计划(COMMON 以外)只能用主账户**(budgetNum > mainNum 报 BEAN_PLAN_ACC_ERROR)；普通计划可用主+副(budgetNum > totalNum 报 BEAN_PLAN_ACC_WARN)，优先占副账户、副不足余量走主。校验后 costAccBeanNum 扣账户、setFreezeNum(=budgetNum) 冻结，事务内 appendBudgetPlanAccLog 记流水；失败发邮件告警。 | BeanPlanWriteServiceImpl.appendBudgetNum / BeanPlanManagerImpl.appendBeanPlanBudgetNum | 高 [代码验证] |
| BR-POP-021 | 回收计划清算(定时)：clearBeanRecoverPlan 前置硬条件与 BR-POP-017 对称——该回收计划的回收 MQ 必须全部消费完(redis 集合 BEAN_RECOVER_MQ_SET scard==0)，否则判为"永远不会清算成功"，发工程师邮件告警并跳过；通过后重跑最近两天日回收统计并清算，清算失败再发工程师邮件。回收明细异步链路由 BeanRecoverMessageConsumer 消费(对应 BR-POP-006 recoverPre 补记)。 | BeanRecoverTaskJob.clearBeanRecoverPlan / BeanRecoverPlanManagerImpl.clearBeanPlan | 高 [代码验证] |

> **引用（权威在 pop-bean-man）** BR-POP-010：备案(BeanAccessApplication)是接入授权闸门，决定商家可创建的计划类型(planType/isDirectPlan/isServicePlan)、风控等级上限(riskType)、单笔发豆上限(sendLimit)、渠道(srcCode)。白名单 appName 可绕过备案校验。pop-bean 在 BeanPlanWriteServiceImpl.isMatchApplication / BeanManagerImpl.getApplication 消费该备案做发放/建计划校验（见 BR-POP-014）。正文见 ../pop-bean-man/knowledge/business-rules.md。 [PM口述]

## 业务流程

### 商家发放主流程
```
商家创建发放计划(BeanPlan)
  → 建计划校验：账户开通且非关闭、备案匹配 planType(BR-POP-014)、备案风控上限(BR-POP-003)
  → 校验账户额度 ≥ budgetNum+serviceMoneyBudget（直发/中转仅主账户，服务费仅主账户）
  → recountBeanNum 拆主/副预算、costAccBeanNum 扣账户、setFreezeNum 冻结、saveBudgetNumCache
  → 营销豆判定(AppServiceImpl.isOpenMarketingBean)→ createPlanMarketingPool 建计划豆池(BR-POP-013)
  → 计划置 OPEN(0)，无审核
触发发放：BeanManagerImpl.sendBeanByPin
  → 防重(isSend / setnx)
  → validateBeanAccount(账户非关闭) + validatePlanForSendBean(未关闭/暂停/在期)
  → 风控(仅 beanConsumerRisk 开启；null/10/16 放行；用户分>阈值拒发)
  → checkSendTimeLimit(每天/每活动次数) + 单笔上限(sendLimit)
  → decrBudgetNumCache 扣预算缓存(不足回滚 + BEAN_PLAN_NOT_ENOUGH)
  → beanSendWay 空(默认)→ sendPre 发 MQ(异步)；非空→ processSendBeanMessage 同步入账
异步消费(两级)：
  BeanMessagePreConsumer.recount → 拆主/副账户(优先副) → 再发 MQ
  → BeanMessageConsumer → processSendBeanMessage(asyn=true)
     → sendUserBean → BeanGatewayServiceImpl.incomeUserBean → JingBeanJsfFacade.incomeBeans
     → 写 mysql/es 明细；失败则落 BeanSendMqPO 待 work 重试
```

### 商家充值
```
BeanAccountWriteService 充值 → rechargeBeanAccount → 账户余额增加 → 流水 BeanAccountFlowRecord
失败流水由 BeanChargeJob.doCharge 定时重试
```

### 京豆回收
```
发现异常发放 → 创建回收计划(BeanRecoverPlanWriteService)
  → BeanRecoverManagerImpl.recover：setnx 防重 → 同步 consumeBeans 强制扣豆
     → 失败立即抛 BEAN_RECOVER_ERROR；成功后 recoverPre 发 MQ 仅补记明细
```

### 计划清算与收费（定时）
```
BeanTaskJob.chargeFee   → 扫描需收费计划，收服务费(转事业部豆池)后清算
BeanTaskJob.clearBeanPlan → 关闭/到期计划清算，前置：发放 MQ 全部消费完，否则告警跳过
BeanTaskJob.saveBeanDaily → 统计昨日各计划日消耗
BeanRecoverTaskJob.clearBeanRecoverPlan → 关闭/到期回收计划清算，前置：回收 MQ 全部消费完，否则告警跳过
```

## 上下游依赖

| 方向 | 系统 | 交互内容 | 备注 |
|------|------|---------|------|
| 上游 | pop-bean-man | 接入审批、计划/账户管理 | 运维后台，备案 SoT |
| 下游 | jifen-soa / JPOS 京豆池 | 用户入账(JingBeanJsfFacade.incomeBeans)、回收强制消费(consumeBeans) | RPC/JSF |
| 下游 | jingbean-data-work | 失败发豆 MQ(BeanSendMqPO) 定时重试 | work 仓 |
| 内部 | gateway 层 | BeanWriteServiceImpl 作为 JSF 网关、注入 ignoreAuth | [代码验证] |
