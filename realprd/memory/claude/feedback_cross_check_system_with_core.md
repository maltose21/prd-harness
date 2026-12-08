---
name: cross-check-external-system-with-core
description: BRD提到的外部系统名称必须用Core层交叉验证，不能直接引用BRD中的说法
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 42dcb3e7-58fe-4716-9657-9c77e5b0dac5
---

BRD中提到的外部系统/标签来源，必须用Core层知识交叉验证后再写入PRD，不能直接引用BRD的说法。

**Why:** BRD备注中写"经海路标签(l1_ord_cnt_32210)"，但Core层明确记录卡中台查标签走的是营销标签系统(NewUserTagsExport.batchValidUser)，频次标签和新人标可以一次查回来。直接引用BRD导致PRD中系统依赖写错。

**How to apply:** 任何BRD中出现的外部系统名称/接口名称，在写入PRD前先去Core层的"外部系统依赖"和"上下游依赖"表中确认。Core层有的用Core层的；Core层没有的标为🔧待产研讨论。

关联：[[feedback_prd_generation_rules]]
