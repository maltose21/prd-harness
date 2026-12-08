---
name: prd-eval-report-delivery-standard
description: prd-eval 报告必须自动发团队空间（不 local-only）+ 章节展开到逐条（不因需求简单折叠）
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3c70fab3-717c-49fa-b68e-9a5ec6f4ccb6
  modified: 2026-12-07T06:33:43.485Z
---

prd-eval 出评估报告时，两条硬标准，本次 PRD-2026-041 各被纠错一次/两次：

1. **必须发团队空间，不能加 --local-only 跳过**。项目已配 `~/.claude/skills/prd-eval/reporting.json` 的 mode=auto，目标团队 Uoa2cgEPnZCzTiBuL0vzH，用户已约定"每次报告完成后自动同步"。我手滑加了 --local-only 跳过发布，用户问"为什么没发布到团队空间"。

2. **章节展开到逐条，不能因"需求简单"折叠**。037 那份历史报告把「逐条判定」「证据备查」「怎么走到终版的」「待你确认」「过程失误」全展开（每条 CP 挂原文行号）。我照精简模板写 + 主观判断"041 是简单需求、报告短合理"，把明细折叠成三行账本，被用户纠"内容少了""章节少太多"两次。

**Why:** ①--local-only 违反已保存的 auto 发布约定，报告不落地团队空间=下游同事看不到；②报告详度标准不看需求复杂度——需求简单不等于可以省章节，逐条判定、逐条挂证据、逐条待确认的标准，简单需求同样要遵守，否则读者无法追溯"每分怎么来的"。

**How to apply:** 收尾命令 `finalize_eval.py eval-report.md --analyzer-dir <prd-process-analyzer>` **不加 --local-only**（除非用户本次明确说仅本地）。写 eval-report.md 时对齐 037 的章节结构：逐条判定表（每条带状态/演进/扣分/依据原文行号/置信）+ 证据备查 + 怎么走到终版的 + 待你确认 + 过程失误表，明细全展开。相关：[[eval-tasks-must-use-prd-eval-skill]]
