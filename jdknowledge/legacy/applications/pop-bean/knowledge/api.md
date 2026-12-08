# pop-bean 接口契约（api）

> 单应用真实接口事实层。来源：code-context/pop-bean.md 入口/调用链段 + core/pop-bean.md 流程段 + architecture.md 跨系统接口清单。

## 核心 Service 入口（pop-bean 侧）

| 入口 | 职责 | 关联规则 |
|------|------|---------|
| BeanWriteService | 京豆发放（写） | BR-POP-004, BR-POP-008 |
| BeanRetrieveService | 京豆查询（读） | BR-POP-004 |
| BeanAccountWriteService | 商家账户写操作 | BR-POP-001 |
| BeanAccountRetrieveService | 商家账户读操作 | BR-POP-010 |
| BeanPlanWriteService | 发放计划管理 | BR-POP-002/009/013 |
| BeanPlanRetrieveService | 发放计划查询 | BR-POP-009 |
| BeanRecoverPlanWriteService | 回收计划 | BR-POP-006 |
| BeanValidateService | 发放校验 | BR-POP-005 |

> API 层读写分离：BeanWriteService(写) / BeanRetrieveService(读)。[BR-POP-004]

## 商家发放主流程调用链

```
BeanManagerImpl.sendBeanByPin (pop-bean)
    → 防重（redis setnx）
    → BeanValidateService.validate()（客户端 ip/pin、来源账户类型授权(备案)、账户状态非关闭；
        默认 ignoreAuth=1 不校验 pin 操作权限，不校验余额）
    → validatePlanForSendBean（计划可发：未关闭/暂停/在期）
    → checkSendTimeLimit（频控：每人每天 EVERYDAY_TIMES/每活动 EVERYACTIVITY_TIMES）、单笔上限（备案 sendLimit）
    → decrBudgetNumCache（扣计划预算缓存，账户额度在计划创建时已冻结/扣减；不足回滚报错 BEAN_PLAN_NOT_ENOUGH）
    → checkRisk（仅当全局开关 beanConsumerRisk 开启；按计划等级映射阈值，用户风险分超阈值拒发）
    → beanMqProducer.sendPre（发 MQ，异步）  ← 受开关 beanSendWay 控制，非空时改为同步当场入账
  → [MQ 消费侧] processSendBeanMessage → sendUserBean → BeanGatewayServiceImpl.incomeUserBean
        → [JSF] JingBeanJsfFacade.incomeBeans（JPOS 京豆池入账；回收用 consumeBeans）
        → 主/副账户拆分(recount，仅在此消费侧执行)、记发放日志 BeanLog；MQ 失败重试3次+回滚预算
  → 返回结果
```

**发放核心入参**：商家标识(venderId) + 发放规则 + 目标用户(pin) + 客户端 ip。
**发放核心出参**：发放结果、账户余额、发放明细。

## 商家充值流程

```
商家发起充值 → BeanAccountWriteService 操作 → 账户余额增加 → 记录流水(BeanAccountFlowRecord)
```

## 京豆回收流程

```
发现异常发放 → 创建回收计划(BeanRecoverPlanWriteService)
    → 执行回收：beanGatewayService.consumeBeans → [JSF] jingBeanJsfFacade.consumeBeans（jifen-soa 强制消费）
        → 失败即抛 BEAN_RECOVER_ERROR；成功后 recoverPre 发 MQ 仅写回收明细
    → 记录回收结果
```

## 计划创建流程（额度冻结）

```
商家创建发放计划(BeanPlan)
  → 校验账户可用额度 ≥ 计划预算 + 服务费预算（BeanPlanManagerImpl:226-258）
  → 冻结/扣减额度（setFreezeNum + costAccBeanNum）
  → 计划创建即生效（状态 OPEN=0，无审核节点）
  → FEE 计划：按 serviceMoneyBudget 冻结主账户额度
  → isOpenMarketingBean=true：设 marketingEffectiveDays + createPlanMarketingPool 建计划豆池（营销豆按到期日）
```

## 跨系统接口

接收（作为被调方）：
| 调用方 | 入口 | 场景 | 来源 |
|--------|------|------|------|
| pop-bean-man BeanPlanService | BeanPlanWriteService | 计划管理 | architecture.md |
| pop-bean-man BeanAccountService | BeanAccountWriteService / RetrieveService | 账户管理 | architecture.md |
| pop-bean-man BeanAccessApplicationService | BeanAccountWriteService | 接入审批后开户 | architecture.md |

发起（作为调用方）：
| 调用方(pop-bean) | 被调方(jifen-soa) | 场景 | 来源 |
|-----------------|-----------------|------|------|
| BeanWriteServiceImpl | JingBeanCommonRpcServiceImpl → IncomeJfDomainService（经 JingBeanJsfFacade.incomeBeans） | 商家发放京豆入账 | architecture.md, BR-POP-008 |
| BeanRecoverPlanWriteServiceImpl | EnforceConsumeJfDomainService（经 jingBeanJsfFacade.consumeBeans） | 异常京豆回收（强制消费） | architecture.md, BR-POP-006 |
