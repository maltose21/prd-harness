---
name: dont-ask-what-aggregation-dimension-code-defines
description: 追问聚合/分组维度前必先查代码现状按什么维度聚合，聚合维度是代码事实不该抛给PM
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 6c8d1331-ff1f-42cb-aafa-a80fec667c5c
---

追问"要不要按某维度聚合/切分"之前，必须先查代码现状到底按什么维度聚合，聚合维度是代码既定事实，不是产品澄清项。

**Why**：周饭卡月卡需求里，我把"月卡聚合单元是否要区分收货地址"当 [产品] 追问抛给 PM，被当场纠正"不该问这个问题，你需要查月卡/代我充当前什么维度聚合的"。查证结果：月卡待抵扣单元聚合键=mid(商家维度)，商品按 skuId/skuUuid 关联到卡，聚合过程完全不含收货地址——现状"同商家不同地址"就是合并成一个单元。这是代码 grep 就能定的事实，抛给 PM 属于"问代码已答的问题"（违反 [[exhaust_self_confirmable_before_asking]] 和 [[dont_ask_what_code_already_answers]]）。

**How to apply**：涉及"按X维度聚合/分组/拆单"的需求，先 grep 现状聚合键的构建逻辑（如 buildMidSuitSkuMap、mid拼接口径），确认现状用了哪些维度、没用哪些维度。现状已定的维度直接写进文档（"现状按商家聚合，地址不参与"），只有当"要不要新增一个现状没有的维度"且这是产品价值取舍（非代码事实）时才追问。加波次是新增维度→合理的改动点；地址进不进聚合键→现状已答，除非产品主动要改否则不问。区分"新增维度的产品决策"(可问) vs "现状聚合维度是什么"(自己查)。
