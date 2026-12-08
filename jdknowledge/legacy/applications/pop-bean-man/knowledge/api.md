# pop-bean-man 接口契约（api）

> 单应用真实接口事实层。来源：code-context/index.md（pop-bean-man Service 清单）+ code-context/pop-bean.md 运维调用链 + architecture.md pop-bean-man → pop-bean 接口清单。

## 核心 Service 入口（pop-bean-man 侧）

| Service | 业务能力 | 关联业务规则 |
|---------|---------|------------|
| BeanAccessApplicationService | 接入审批 | BR-POP-010 |
| BeanPlanService | 计划管理（运维） | BR-POP-002, BR-POP-011 |
| BeanAccountService | 账户管理 | BR-POP-001, BR-POP-010 |
| BeanGatewayService | 网关管理 | — |
| BeanSendDetailService | 发送明细 | BR-POP-012 |
| BeanInterfaceApplicationService | 接口申请 | — |
| BeanInterfaceTestService | 接口测试 | — |

## 运维管理调用链（code-context/pop-bean.md）

```
pop-bean-man Web 控制台
    → BeanAccessApplicationService (接入审批)
    → BeanPlanService (计划管理)
    → BeanAccountService (账户管理)
    → BeanGatewayService (网关配置)
    → OaService (OA 审批对接)
```

## 跨系统接口（pop-bean-man → pop-bean，architecture.md）

| 调用方(pop-bean-man) | 被调方(pop-bean) | 场景 |
|--------------------|-----------------|------|
| BeanPlanService | BeanPlanWriteService | 计划管理 |
| BeanAccountService | BeanAccountWriteService / RetrieveService | 账户管理 |
| BeanAccessApplicationService | BeanAccountWriteService | 接入审批后开户 |

## 接入审批闸门（BR-POP-010）

- 备案(BeanAccessApplication)是接入授权闸门，决定商家可创建的计划类型(planType)、风控等级上限(riskType)、单笔发豆上限(sendLimit)、渠道(srcCode)。
- 白名单 appName 可绕过备案校验。
- pop-bean 侧消费此备案：BeanPlanWriteServiceImpl:116-136,300-324；BeanManagerImpl:662-672。

## 外部对接

- OA 审批系统：经 OaService 对接，接入备案申请有 processInstanceID（OA 审批实例）。[BR-POP-002/010]
