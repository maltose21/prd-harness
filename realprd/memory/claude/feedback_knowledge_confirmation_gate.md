---
name: feedback-knowledge-confirmation-gate
description: 知识库的自动沉淀和过期处理都需要 PM 确认，不能静默执行
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 72f41584-c023-4918-b88d-8f6079b07b1e
---

知识库变更必须经过 PM 确认，不能自动静默写入或删除。

**Why:** 初期系统还没有足够的置信度做自动决策。错误的规则一旦沉淀会污染后续所有分析；过期标记如果误判也会导致有效知识被降权。PM 需要掌控知识库的内容质量。

**How to apply:**
- 自动沉淀的规则（learned-rules）写入前展示给 PM 确认："我从本次分析中提炼了以下规则，确认后写入知识库"
- 过期标记触发时，不是直接降低置信度，而是先问 PM："以下知识源已超过保鲜期，是否仍然有效？"
- 两者都采用「提议 → 确认 → 生效」模式
- 后期当系统积累足够正确率后，可以逐步放宽为"静默写入 + 批量审核"
