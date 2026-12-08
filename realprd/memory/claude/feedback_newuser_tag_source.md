---
name: feedback-newuser-tag-source
description: 购物卡新人标是卡中台自己调营销标签查的，不是结算传入（知识库推荐域已于2026-06-11修正）
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 95b9065b-0d86-46e6-9655-6a94a4dc07bc
---

购物卡新人标（判断用户是否充过某卡类型）由卡中台主动调营销标签服务查询，不是由结算中台透传。

**Why:** 知识库 recommendation.md 中写了"新人标由结算传入卡中台（购物卡新人标标签）"，这是错误信息。实际代码实现是卡中台自行查营销标签。PM明确纠正此错误。

**How to apply:** 
1. PRD中涉及新人判断时写"卡中台调营销标签查询"
2. 知识库推荐域该条已修正（knowledge/core/recommendation.md L46 + modules/recommendation.md L98 均已标"卡中台自行调用，非结算传入 [PM纠正 2026-06-11]"）
3. 经海路标签（如购物频次l1_ord_cnt_32210）也是卡中台自己查营销标签，失败时按0次处理

关联：[[feedback-prd-generation-rules]]
