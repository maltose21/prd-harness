# pop-bean-man 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：core/pop-bean.md（BR-POP-002/010 备案模型）+ code-context/index.md 运维 Service 清单。

## 商家接入备案申请（BeanAccessApplication）

接入授权闸门，经 OA 审批。[BR-POP-010, BR-POP-002]

| 字段/属性 | 含义 |
|----------|------|
| processInstanceID | OA 审批流程实例标识（区别于发放计划，备案才走 OA 审批） |
| planType | 备案决定商家可创建的计划类型上限 |
| riskType | 备案决定风控等级上限（限定 BeanPlanRiskLevel 可设上限） |
| sendLimit | 备案决定单笔发豆上限 |
| srcCode | 渠道 |
| appName（白名单） | 白名单 appName 可绕过备案校验 |

> 备案授权的字段在 pop-bean 发放/建计划时被消费校验（BeanPlanWriteServiceImpl:116-136,300-324；BeanManagerImpl:662-672）。计划本身（BeanPlan）的状态机/枚举模型归 pop-bean/data-model.md。

## 接入审批状态机

- 备案申请经 OA 审批流程（OaService 对接），processInstanceID 跟踪审批实例。
- 审批通过后 → BeanAccessApplicationService 触发 BeanAccountWriteService 开户（接入审批后开户）。

> 注：源材料未给出备案审批状态的明确枚举值（如 待审批/通过/驳回）。当前仅可确认"经 OA 审批 + processInstanceID 跟踪 + 通过后开户"的流程语义。具体审批状态枚举 [需补充：代码/PM确认]。

## 运维管理对象（Service 维度）

| 管理对象 | 承载 Service | 说明 |
|---------|------------|------|
| 接入备案 | BeanAccessApplicationService | 备案申请/审批/开户触发 |
| 发放计划（运维视图） | BeanPlanService | 对 pop-bean BeanPlan 的运维管理（模型见 pop-bean/data-model.md） |
| 商家账户（运维视图） | BeanAccountService | 对 pop-bean BeanAccount 的运维管理（模型见 pop-bean/data-model.md） |
| 网关配置 | BeanGatewayService | 网关配置（源材料未给出字段明细，[需补充]） |
| 发送明细 | BeanSendDetailService | 发送明细查询 |
| 接口申请/测试 | BeanInterfaceApplicationService / BeanInterfaceTestService | 接口申请与测试 |
