---
name: read-golden-sample-before-writing
description: 写 PRD/评估报告前先读项目已有成品范例，别凭想象开工
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4c855755-54e8-4861-8ef0-fc216b23f23f
  modified: 2026-12-07T03:19:54.461Z
---

写任何 PRD、评估报告、复盘报告前，先读项目里已有的成品范例，别凭想象开工。

**Why**：本次会话连犯两次同一病根——
1. 写 PRD：没先判形态、没读 GC-INT-001 + integration 模板，拿"做功能"骨架硬套联调需求，导致 10 次纠偏、9 次臆造机制、过程扣 63 分。
2. 写评估：没先读项目里现成的 `PRD-2026-014/process/eval-report.md` 和外部范例，凭想象写了个只有八项指标的摘要，漏掉报告主体（逐条判定/证据备查/过程失误/待你确认），返工三次。

**How to apply**：开工前先 `find` / 读项目里同类型的成品（`docs/prd/*/process/eval-report.md`、`product-prd-framework/05_golden_cases/`、`06_prd_templates/`），看清成品长什么样、主体是什么，再动手。别先读工作流说明就开写——流程说明告诉你"怎么做"，成品范例告诉你"做成什么样"。

关联 [[prd-confirm-system-role-before-scope]]。
