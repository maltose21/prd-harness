---
name: feedback-process-recording-and-learning
description: 系统需要记录过程（追问-确认链路），并从确认结果中自动学习优化后续分析效果
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 72f41584-c023-4918-b88d-8f6079b07b1e
---

系统需要两个机制：
1. **过程记录**：每次分析的追问→回答→确认链路完整保留，可回溯
2. **自动学习优化**：从 PM 的确认/纠正中提取模式，让相似输入下次不再重复犯错或重复追问

**Why:** 需求分析是迭代过程，同一个 domain 的需求往往有相似模式。如果每次都从零开始追问同类问题，效率不会提升。PM 确认过的规则（如"我们的冻结都是账户级别的"）应该成为后续分析的先验知识。

**How to apply:**
- 每次分析 session 保留完整的交互记录（追问+回答+最终确认）
- 从确认结果中提取可复用的规则（domain-level patterns），写入知识库
- 下次遇到相似场景时，直接引用已学习的规则而非重新追问
- 被 PM 纠正的分析结果也要记录，避免重复犯错
