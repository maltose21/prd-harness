# pop-bean 职责边界（POP 商家京豆服务）

> 单应用真实系统事实层。来源：core/global.md 模块地图 + core/pop-bean.md 定位段 + architecture.md SoT + code-context/pop-bean.md 分层。
> 保留代码级标识符（类名/服务名/枚举/常量）。

## 一句话定位

POP 商家京豆服务：管理 POP 商家京豆全生命周期——商家账户充值、发放计划创建（建即生效，无计划级审核）、京豆发送（定向/批量）、京豆回收、服务费。[core/pop-bean.md]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 商家京豆账户 | pop-bean | architecture.md |
| 发放计划 | pop-bean | architecture.md |

## 做什么（职责清单）

- **商家账户（BeanAccount）**：开通、充值（BeanAccChargeType RECHARGE=1/CONVERSION=2）、主/副账户资金机制、额度冻结、账户注销。流水 BeanAccountFlowRecord。[BR-POP-001/011]
- **发放计划（BeanPlan）**：创建即生效（OPEN=0，无计划级审核）、计划类型（COMMON/FEE/DIRECT/LOOP/TRANSFER）、风控等级（BeanPlanRiskLevel 11-16）、状态流转、营销豆/普通豆分流。[BR-POP-002/003/009/013]
- **京豆发送（sendBeanByPin）**：读写分离（BeanWriteService/BeanRetrieveService）、发放校验（BeanValidateService）、频控/防重/单笔上限、扣减计划预算缓存、按计划风控等级校验收豆用户、异步/同步入账。[BR-POP-004/005/008/012]
- **京豆回收（BeanRecoverPlan）**：异常发放回收（type=8 LOOP），同步强制扣豆（经 jifen-soa 强制消费）。[BR-POP-006]
- **服务费（FEE type=2）**：按 serviceMoneyBudget 预算冻结主账户，费额由调用方传入，收取=转移京豆至采销事业部豆池。[BR-POP-007]

## 不做什么（边界）

- 不做商家接入备案审批（BeanAccessApplication / OA 审批归 pop-bean-man，pop-bean 仅读取备案做发放校验闸门）
- 不做网关配置/接口测试/接口申请（归 pop-bean-man）
- 不做实际京豆入账落库（经 JingBeanJsfFacade 调 jifen-soa/JPOS 京豆池）

## 在组织中的位置

- **上游（调用方）**：pop-bean-man（接入审批后开户、计划管理、账户管理）、商家营销系统
- **下游（被调方）**：jifen-soa（实际京豆入账经 JingBeanJsfFacade.incomeBeans；回收经 consumeBeans→EnforceConsumeJfDomainService 强制消费）

## 架构分层（code-context/pop-bean.md）

```
pop-market-center-web        → Web 层（Struts Action）
pop-market-center-gateway    → JSF 网关层（对外暴露 RPC）
pop-market-center-api        → API 定义（接口 + 领域模型）
pop-market-center-service    → 业务逻辑层
pop-market-center-manager    → 管理层
pop-market-center-rpc        → 外部 RPC 调用
pop-market-center-dao        → 数据访问
pop-market-center-domain     → 领域模型
```

## 关联知识

- 接口契约 → api.md ｜ 事件契约 → events.md ｜ 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md ｜ 业务规则（权威）→ business-rules.md ｜ 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md ｜ 接入备案规则 → ../pop-bean-man/knowledge/business-rules.md (BR-POP-010)
