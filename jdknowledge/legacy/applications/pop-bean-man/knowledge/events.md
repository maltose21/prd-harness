# pop-bean-man 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：core/pop-bean.md + code-context/pop-bean.md（运维段）。

## 无独立 MQ/事件契约 / none identified from current sources

当前源材料（core/pop-bean.md、code-context/pop-bean.md、architecture.md）中未识别到 pop-bean-man 自身发起或消费的 MQ/事件 topic。

pop-bean-man 与下游交互方式：
- 对 pop-bean：同步 JSF/RPC 调用（计划管理 BeanPlanService→BeanPlanWriteService、账户管理 BeanAccountService→BeanAccountWrite/RetrieveService、接入审批后开户 BeanAccessApplicationService→BeanAccountWriteService）。
- 对 OA 审批系统：经 OaService 同步对接，接入备案申请关联 processInstanceID（OA 审批流程实例标识，非本系统 MQ topic）。

> 与发放/入账相关的 MQ（beanMqProducer.sendPre / recoverPre）落点在 pop-bean，见 ../pop-bean/knowledge/events.md。
