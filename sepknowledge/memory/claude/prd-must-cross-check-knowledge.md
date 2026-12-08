---
name: prd-must-cross-check-knowledge
description: PRD撰写阶段必须主动做三项知识库交叉验证，不能等PM追问才发现问题
metadata: 
  node_type: memory
  type: feedback
  originSessionId: a0c04892-78c1-4e38-934c-8a507138d93e
---

PRD 撰写的 Phase 1（提取）和 Phase 2（接地）阶段，必须主动做三项知识库交叉验证：

1. **术语表验证系统归属** — 逐条用 glossary.md 校验 BRD 中提到的系统/能力归属，发现归属写错时立即标记
2. **已有能力 diff** — 新需求项必须与知识库中模块已有能力做比对，识别出"这是替代已有策略、并行新增、还是全新能力"
3. **职责边界过滤** — 按 global.md "做什么/不做什么" 逐条过滤 BRD 需求项，越界的在 Phase 0 就排除

**Why:** PM 在实际使用 realprd 时发现三个本应被知识库拦住的问题（赠卡系统归属、新旧策略关系、活动编辑越界），都是后来 PM 追问才补做的核对，说明核对环节没有内嵌在 PRD 流程里。
**How to apply:** 嵌入 prd-pipeline 的 Phase 1（提取后立即 diff）和 Phase 2（接地时逐条校验），作为强制步骤而非可选建议。[[prd-phase-no-knowledge-write]]
