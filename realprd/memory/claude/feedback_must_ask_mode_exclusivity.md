---
name: must-ask-mode-exclusivity
description: 多模式/多策略出现时必须追问互斥还是共存关系
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 42dcb3e7-58fe-4716-9657-9c77e5b0dac5
---

BRD描述"支持模式A和模式B"/"支持策略一和策略二"时，必须追问模式间的互斥/共存关系。

**Why:** PRD-2026-005中复购上浮有"固定上浮"和"区分人群上浮"两种子模式，PM明确"二选一，不会共存"。我写了"两种子模式"但没追问也没写明互斥，导致研发评审时问出来。

**How to apply:** 提取阶段遇到同一功能点内的多种模式/策略时，必须追问："这些模式是二选一还是可以同时生效？切换机制是什么？"即使BRD看起来像是互斥的，也要追问确认。

已同步写入 harness：
- extract-guide.md 新增"多模式/多策略互斥关系"模糊检测规则
- modules/recommendation.md 新增 RD8(多策略互斥关系) 维度

关联：[[feedback_must_ask_selection_logic]]
