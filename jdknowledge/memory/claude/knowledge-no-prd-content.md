---
name: knowledge-no-prd-content
description: PRD 阶段不写入知识库；知识库写入只通过 /distill、/learn、/harvest 三条路径
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 7251d0b4-735d-42bb-90a5-e337df28275e
  modified: 2026-08-12T01:33:42.228Z
---

PRD 阶段（/extract、/draft、/deliver）不向知识库写入任何内容。产品文档是中间产物，评审过程反复修改，不应沉淀到知识库。

**Why:** PM 明确要求知识库保持代码来源的纯净性。CLAUDE.md 核心原则 #12 已固化此规则。

**How to apply:** /extract、/draft、/deliver 流程中不提议将需求内容写入知识库。合法写入路径只有三条（5 层架构下的落点）：
- `/distill` — 产品认知蒸馏，写入 `domains/finance/knowledge/`（领域层）或 `applications/<repo>/knowledge/product-cognition.md`（模块产品认知）
- `/learn` — 业务规则学习，写入 `domains/finance/knowledge/`（constitution/registry/glossary/learned-rules）或 `applications/<repo>/product-cognition.md`
- `/harvest` — 终版 PRD 确认后的知识采集，写入 `domains/finance/` 或 `applications/<repo>/product-cognition.md`（参见 [[feedback-tech-path-no-ask-pm]]：技术路径类信息仍从代码分析）
- 代码真相（`applications/<repo>/knowledge/`）只由 `/sync-core` 从代码写入，任何沉淀命令不得触碰（见 [[jdbean-no-core-edit-rule]]）
