---
name: verify-mapping-before-binding
description: "用户给的映射表/对应关系(哪条规则配哪个slug、哪个字段对哪个值)不能盲从,绑定前先核对语义方向是否真的一致"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 28db8dd4-dd9f-42b6-a6dc-b21b2e67fda2
  modified: 2026-08-11T06:55:06.131Z
---

用户在任务里给出"A 该对应 B"的映射表时,绑定/套用前必须自己核对每一对的语义方向是否真的一致,发现指错的宁可不绑并记录,不照表盲从。

**Why:** 2026-08-11 给 CLAUDE.md 核心规则绑失败模式锚点时,任务书的候选 slug 里 `prd-must-be-solution-not-flow` 看似该绑"原则1(只产出产品级PRD/截断)"。但核对后发现语义相反:原则1 是"截断上界——别越界写研发契约",该 slug 是"方案下界——别写太浅成流水账"。硬绑会把规则指向相反含义。按止损"拿不准不绑"跳过,用户认可("对"→"记")。

**How to apply:** 凡任务给了映射/对应/配对关系(规则↔slug、字段↔值、缺口↔归属侧等),对每一对做一次方向核对:两者说的是不是同一件事、方向一致?不一致就不绑/不套,在 PROGRESS 或回执里记一句原因。相关:[[prd-product-layer-truncation]]、[[prd-must-be-solution-not-flow]]。
