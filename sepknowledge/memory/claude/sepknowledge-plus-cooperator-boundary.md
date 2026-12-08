---
name: sepknowledge-plus-cooperator-boundary
description: PLUS异业(类型码29)下发链路——积分商城只调PLUS系统、不直连异业方；pin↔openId等账号转化由PLUS侧做
metadata: 
  node_type: memory
  type: project
  originSessionId: fb522a57-5c5b-43df-a99e-157cd3ab0e8d
  modified: 2026-09-14T03:27:50.655Z
---

**积分商城 PLUS异业(PLUS_COOPERATOR，类型码29) 的下发边界**：积分商城**只跟 PLUS 系统交互，不直连异业方（如英雄联盟）**。

链路：积分商城 → **PLUS 系统**（`com.jd.go.plus.cooperator.sdk.GoCooperatorExchangeTradeRpc`，spring consumer 注释即"Plus异业合作交易接口"）→ 异业方（英雄联盟等）。积分商城把「账号类型（商品模式，如 code=6 京东pin-openId）+ 用户京东pin」传给 PLUS，**pin↔openId 等跨类型账号转化、以及对接具体异业方，都由 PLUS 侧完成**。

**Why**：PRD-2026-022（异业新增商品模式京东pin-openId）时我犯了核心错误——把"下发给异业方"理解成积分商城直连英雄联盟、由英雄联盟侧换 openId。PM 纠正："积分商城不直接和异业交互，只和 plus 系统交互。"代码坐实：下发 RPC 接口在 `com.jd.go.plus`（PLUS）域下，不是异业接口；发给哪个异业方由店铺/业务组 appKey 路由，PLUS 侧按此对接。

**How to apply**：
- 写 PLUS异业相关 PRD 时，下发侧一律表述为"积分商城传 X 给 **PLUS 系统**，由 PLUS 转化/对接异业"，**不要写成"传给异业方/由异业侧换取/直连英雄联盟"**。
- F-越界依赖判定：积分商城对异业的职责边界止于 PLUS，PLUS 才是对接异业的执行方。openId→pin 换取这类能力不在积分商城、也不在积分商城直连的异业，而在 PLUS 侧。
- 上线前置卡点：确认的是"PLUS 系统能接收该账号类型并正确转化+对接异业"，不是"异业方直接就绪"。

关联：[[feedback-core-update-from-code]]（core 从代码写入）、business-rules PLUS异业"店铺动态路由/第三方错误码透传"机制。harvest PRD-2026-022 时应把此边界沉淀进 applications/exchange 或 system-overview。
