---
name: writer-reviewer-loop-design
description: PRD生成采用Writer+Reviewer两个独立agent多轮loop，共享知识库但指令独立，reviewer从KB出发反向验证
metadata: 
  node_type: memory
  type: project
  originSessionId: 95574c90-a691-4ccb-b685-2343d14d6a91
---

PRD Phase 2 采用 Writer-Reviewer Loop 架构（2026-06-15 确定）：

- **prd-writer**：正向构建，knowledge-first resolution（追问前5层查KB）
- **prd-reviewer**：反向验证，6维度独立从KB出发审查（不看writer的checklist）
- 两 agent 共享知识库（Core+Product），但指令独立互不可见
- Reviewer 独有职责：D5 遗漏检测（从KB主动查PRD没写的）
- Loop 最多3轮，终止条件对齐 L0/L1/L2 质量层级
- Phase 3 deliver（裁剪为给人看的精简版）流程不变

**Why:** 
1. 同一份 checklist 给两个 agent 会退化为 linter（只查格式不查正确性）
2. Reviewer 锚定在 KB 事实而非 PRD 结构特征，避免 Goodhart's Law
3. 分层退出让 loop 有确定性终止条件

**How to apply:** /draft 命令触发 draft-pipeline skill 执行此 loop。

关联：[[prd-quality-four-principles]]
