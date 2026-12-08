---
name: realprd-produces-product-solutions
description: "RealPRD 产出的是产品方案（不是\"不出方案\"）——PRD本身即方案，评审评的就是方案"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: af5d28d1-b57d-4411-8309-e5e95b5e3925
---

RealPRD **产出产品方案**，PRD 本身就是方案（拆哪几个功能点、入参出参、新老分流、边界异常处理），评审评的也是这套方案。

**Why**：我曾连续两轮把核心原则第1条"只产出产品级PRD"错读成"realprd不出方案"，拿它当理由否掉一堆改进方向，被 PM 连纠两次——"不出技术方案这个说法有问题，否则做这个项目干什么？基于BRD输出PRD不就是要出方案吗？"。"产品级"约束的是**不写技术实现细节**（改哪张表/动哪个接口归研发TRD），**不是不出方案**。

**How to apply**：任何时候不要说/不要假设"realprd不出方案"。它出**产品方案**，只是不出**技术方案**。sep(积分商城)升级和 realprd 的差别不在"出不出方案"，在"出方案前查不查证现状"。呼应 [[feedback_aprd_no_unverified_tech_mapping]]（技术映射归研发）、[[realprd_reasoning_agent_direction]]。
