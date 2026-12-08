# pop-bean 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：core/pop-bean.md（BR-POP-006/008/012）+ code-context/pop-bean.md 调用链。

## 发放入账 MQ（beanMqProducer.sendPre，BR-POP-008）

- **入账时机受全局开关 `beanSendWay` 控制**：
  - 开关为空（默认）→ **异步**：发 MQ → 消费侧 processSendBeanMessage → sendUserBean → BeanGatewayServiceImpl.incomeUserBean → JingBeanJsfFacade.incomeBeans 入账（主副账户拆分 recount 在消费侧完成）。
  - 开关非空 → **同步**当场入账（不走 MQ）。
- 异步发 MQ 失败重试 3 次并回滚计划预算。BeanManagerImpl:330-342,463-485。

## 回收明细 MQ（recoverPre，BR-POP-006）

- 回收=对用户账户**同步**强制扣豆（beanGatewayService.consumeBeans→jingBeanJsfFacade.consumeBeans），失败即抛 BEAN_RECOVER_ERROR。
- **成功后 recoverPre 发 MQ 仅写回收明细**（与发放的"异步入账"不对称：回收主体动作是同步的，MQ 只补记明细）。BeanRecoverManagerImpl:134-224。

## 发放频控/防重（非 MQ，附记）

- 发放频控与防重：每人每天(EVERYDAY_TIMES)/每活动(EVERYACTIVITY_TIMES)次数限制(sendRule+sendTimes)、单笔上限(sendLimit)、redis setnx 防重；发放失败回滚预算+次数。BeanManagerImpl:847-886,301-309。[BR-POP-012]
