# pop-bean-man 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：core/pop-bean.md（备案/审批相关）+ code-context/pop-bean.md。

## 关键历史决策

- **接入备案与发放计划分离**：走 OA 审批的是"商家接入备案申请 BeanAccessApplication"（有 processInstanceID），与发放计划无关——发放计划创建即生效无审核。这是 pop-bean-man（接入审批）与 pop-bean（发放计划）的职责边界。[BR-POP-002, BR-POP-010]

## 已知风险点（来自业务规则）

- **白名单 appName 可绕过备案校验**：白名单 appName 可绕过备案授权闸门，可能跳过 planType/riskType/sendLimit/srcCode 的限定，存在越权发放风险。[BR-POP-010]
- **备案授权上限决定下游发放边界**：备案 riskType 限定商家可创建的计划风控等级上限、sendLimit 限定单笔上限——备案配置错误会直接放大 pop-bean 发放风险面。[BR-POP-003/010]

## 待补充/未知项

- **备案审批状态枚举未明**：源材料未给出接入备案审批状态的明确枚举（待审批/通过/驳回等），仅确认经 OA 审批 + processInstanceID 跟踪。[需补充：代码/PM确认]
- **网关配置字段明细未明**：BeanGatewayService 网关配置的具体字段/项源材料未给出。[需补充]

## 历史坑与已排除方案

- [待PM补充]
