---
name: sepknowledge-prd-2026-019-batch-inventory-handoff
description: "PRD-2026-019 批量追加库存续做起点——代码取证已落盘(4gap全成立),extract未启动,新会话从 docs/prd/PRD-2026-019/HANDOFF.md 直接进 extract"
metadata: 
  node_type: memory
  type: project
  originSessionId: 9154525c-e67c-44a3-88eb-062b70041d98
  modified: 2026-08-24T05:44:35.603Z
---

# PRD-2026-019：批量追加库存任务（续做起点）

需求：商家后台「活动商品定时追加库存任务」单条→批量（批量创建 日期范围×每日时刻×多商品×每日量 / 批量管理+撤销 / 执行结果可见）。PM 明确"历史做过,当新任务做"。

**状态（2026-08-24）**：代码取证已完成并落盘,extract 未启动,等新会话续做。
- 续做起点：`docs/prd/PRD-2026-019/HANDOFF.md`
- 取证证据：`docs/prd/PRD-2026-019/process/gap-evidence-v1.md`（4gap 全成立/伊藤/放大坑,全带 file:line,2026-08-21 取,新会话先复核新鲜度）

**关键先验**：判定=要改底层（工作量中,worker 扫描不变=最大安全点）；批量入口应升页面级（非单商品行内齿轮）；PM 历史决策见 005（撤销只撤未执行/每商品一个量/过期不补/青绿不屏蔽,须重新确认）。

**How to apply**：PM 再提批量追加库存/这个需求 → 读 HANDOFF.md,从取证直接进 extract,别重跑取证、别照搬历史结构。关联 [[sepknowledge-prd-2026-005-batch-inventory-task]] [[sepknowledge-prd-2026-003-batch-stock]]。
