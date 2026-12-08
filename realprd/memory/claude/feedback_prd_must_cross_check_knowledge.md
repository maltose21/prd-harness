---
name: prd-must-cross-check-knowledge
description: PRD撰写阶段必须主动做三项知识库交叉验证，不能等PM追问才发现问题
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 3e7b1901-8de9-4b72-86b1-8058f00eea0e
---

PRD 撰写过程中必须内嵌三项交叉验证，而非写完后才核对：

1. **术语表验证**：PRD 中涉及的每个系统归属、底层能力，逐条和 global.md 术语表交叉验证。不能直接采信 BRD 原文的系统描述。
2. **已有能力 diff**：Phase 1 提取需求项后，必须和知识库中该模块的"已有策略/能力"做 diff，识别是替代、并行还是新增，并在 PRD 中明确标注。
3. **职责边界过滤**：Phase 0 识别阶段，用 global.md 的"不做什么"清单逐条过滤 BRD 需求项，不属于卡中台职责的直接排除，不写入 PRD。

**Why:** PM 在 PRD-2026-002 中指出三个问题本应在撰写阶段就发现：(1) E卡赠卡底层是E卡系统非红包，术语表已有但未核对；(2) 新拉新策略替代现有1分购+贴边，知识库已有但未做 diff；(3) 活动编辑不属于卡中台，"不做什么"已列但未过滤。

**How to apply:** 在 prd-structurizer 的 Phase 1 结束、Phase 2 开始前，强制执行这三项验证。验证结果直接写入 PRD 的业务规则和边界条件中，不作为单独的"核对报告"。
