---
name: feedback-shangxiang-has-amount
description: "商详卡权益场景有金额（当前商品金额），不是\"无金额\"——上浮策略直接适用"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 00a50c3f-68e5-48c1-ad6e-0b2bc2705fb3
---

商详（卡权益楼层）链路有金额入参：当前单个商品的金额。不能说"商详场景无完整订单金额"。

**Why:** PM明确纠正。商详场景的金额就是当前商品价格，与结算场景的待支付金额对应，上浮策略公式直接适用。

**How to apply:** 涉及商详卡权益时，不要假设它没有金额。两条链路（结算/商详）的补贴策略规则一致，只是金额来源不同：结算=待支付金额，商详=当前商品金额。
