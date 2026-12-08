---
name: feedback-prd-three-stages
description: PRD生成分三阶段：提取(需求点+改动点+问题点) → 产品PRD(含分析溯源) → 交付PRD(简洁无溯源)。北极星：更少问题/纠错+更准确
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 292f119c-c240-42a4-8407-d40dc3ffc717
---

PRD 生成必须分三阶段执行，每阶段有独立的北极星指标：

## 第一阶段：提取

**产出**：需求点 + 改动点 + 问题点清单
- 需求点：BRD 中提到的功能需求
- 改动点：涉及哪些系统/模块的什么变更
- 问题点：需要业务/产品/研发回答的问题（带路由标签）

**北极星**：更少的问题 + 更准确的 PRD。随着知识库完善和能力提升，问题数量应逐渐减少。
**PM 动作**：拿问题清单逐个确认，回答后进入第二阶段。

## 第二阶段：产品 PRD

**产出**：面向产品的完整 PRD，包含分析过程和信息来源标注（`[from:xxx]`）
**北极星**：更少的纠错 + 更准确的 PRD
**内部机制**：prd-writer + prd-reviewer 两 agent 多轮 loop 先内部收敛，再交 PM 审阅。质量分层 L0/L1/L2，详见 [[prd-quality-four-principles]] 和 [[writer-reviewer-loop-design]]。
**PM 动作**：Review 并纠错，确认后进入第三阶段。

## 第三阶段：交付 PRD

**产出**：去掉分析和信息来源的简洁版 PRD，以简洁准确为主
**北极星**：更少的纠错 + 更准确的 PRD
**PM 动作**：终版确认，之后可用 /harvest 沉淀知识。

**Why:** PM 明确要求分阶段处理，不要一次性输出。第一阶段的问题清单是 PM 去各方确认的工作工具，第二阶段的溯源是 PM review 的依据，第三阶段的简洁版是最终交付物。

**How to apply:** 每次 PRD 生成任务严格按三阶段执行，不跳阶段。每阶段等 PM 确认后才进入下一阶段。
