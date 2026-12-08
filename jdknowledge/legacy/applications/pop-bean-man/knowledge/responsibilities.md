# pop-bean-man 职责边界（POP 京豆运维后台）

> 单应用真实系统事实层。来源：core/global.md 模块地图 + core/pop-bean.md 审批上游段 + architecture.md SoT + code-context/index.md + code-context/pop-bean.md 运维段。
> 保留代码级标识符（类名/服务名）。

## 一句话定位

POP 京豆运维后台：商家接入审批（OA）、网关配置、发放监控、接口测试。是 pop-bean 的运维管理上游。[core/global.md]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 接入审批状态 | pop-bean-man | architecture.md |
| 网关配置 | pop-bean-man | architecture.md |

## 做什么（职责清单）

- **商家接入审批（BeanAccessApplication）**：接入备案申请（OA 审批，有 processInstanceID）、审批后开户。备案是接入授权闸门，决定商家可创建的计划类型(planType)、风控等级上限(riskType)、单笔发豆上限(sendLimit)、渠道(srcCode)。[BR-POP-010]
- **计划管理（运维侧）**：BeanPlanService（运维后台对 pop-bean 计划的管理）。[BR-POP-002/011]
- **账户管理（运维侧）**：BeanAccountService（账户管理，经 pop-bean BeanAccountWrite/RetrieveService）。[BR-POP-001/010]
- **网关管理**：BeanGatewayService（网关配置）。
- **发送明细**：BeanSendDetailService（发送明细查询）。[BR-POP-012]
- **接口申请/测试**：BeanInterfaceApplicationService（接口申请）、BeanInterfaceTestService（接口测试）。
- **OA 审批对接**：OaService。

## 不做什么（边界）

- 不做实际京豆账户充值/发放/回收落账（归 pop-bean）
- 不做京豆账务核心（归 jifen-soa / marketingbeans）

## 在组织中的位置

- **下游（被调方/被管理方）**：pop-bean（计划管理→BeanPlanWriteService、账户管理→BeanAccountWrite/RetrieveService、接入审批后开户→BeanAccountWriteService）
- **外部**：OA 审批系统（OaService 对接）
- 运维入口：pop-bean-man Web 控制台（运营/运维人员操作）

## 关联知识

- 接口契约 → api.md ｜ 事件契约 → events.md ｜ 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md ｜ 业务规则（权威）→ business-rules.md ｜ 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md ｜ 商家发放/计划/账户规则 → ../pop-bean/knowledge/business-rules.md
