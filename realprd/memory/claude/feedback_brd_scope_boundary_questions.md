---
name: brd-scope-boundary-questions
description: BRD待办中@其他系统的决策点不应作为卡中台PRD追问项，只追问卡中台直接负责的决策
metadata: 
  node_type: memory
  type: feedback
  originSessionId: f750967b-7961-43db-84db-a9283ea01038
---

BRD待办/讨论中涉及其他系统的决策点（如激励系统的活动编辑能力、E卡系统的过期方案选择），不应作为卡中台PRD的追问项。

**Why:** PM在PRD-2026-003中纠正——Q2(E卡活动编辑)和Q3(赠卡过期方案)都是其他系统的决策，卡中台PM不关注也不决策。BRD待办中@朱铭/@常艳的事项，说明这些决策归其他角色。

**How to apply:** 提取BRD时，先按"涉及系统及对接人"表判断每条待办/讨论的归属系统。只对归属"卡中台"的决策点生成[产品]追问。其他系统的决策标为上下游依赖，不追问。

[[feedback_scope_filtering]] [[feedback_prd_scope_boundary]]
