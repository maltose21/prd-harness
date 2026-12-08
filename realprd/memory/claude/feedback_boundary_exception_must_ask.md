---
name: feedback-boundary-exception-must-ask
description: 边界条件和异常场景不能自行推断，必须向PM追问确认后才能写入PRD
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 72f41584-c023-4918-b88d-8f6079b07b1e
---

边界条件和异常场景是产品方案的核心部分，系统不能自行推断填入，必须追问 PM 确认。

**Why:** 边界条件和异常场景直接决定功能范围和验收标准。系统推断的"合理边界"可能和业务实际不一致（比如"余额为0时不展示"可能对某些场景不适用）。这些是产品能回答也必须回答的问题。

**How to apply:**
- Phase 1 EXTRACT 后，对每个需求项的边界条件和异常场景生成追问（标记为 [产品]）
- 不自行填写"排除：xxx"或"异常：xxx → 返回空"
- 等 PM 确认后再写入，标注 [from:PM确认]
- 若 PM 说"你先列出来我确认"，可以列出候选项供选择，但不能直接定稿
