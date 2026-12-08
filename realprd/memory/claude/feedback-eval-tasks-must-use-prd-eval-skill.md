---
name: eval-tasks-must-use-prd-eval-skill
description: "对已完成PRD做复盘/评价/过程分析必须invoke prd-eval，不能因\"上下文里有过程记忆\"自己总结"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 3a0ad24a-e805-48af-a901-b4dfca1bbcdf
  modified: 2026-12-07T06:37:08.619Z
---

用户问"复盘这次PRD生成过程/评价生成质量"时，必须 Skill(prd-eval)（用户明说单侧时用 prd-process-analyzer 或 prd-changepoint-scorer），不能自己总结——哪怕生成过程全在自己上下文里。

**Why:** ①自己评自己违反 pipeline 独立性原则：生成是我跑的、复盘再由我做=generator 当 evaluator，只凭存活记忆不做 transcript 双源交叉，带幸存者偏差；②skill-observer 采集不到，团队度量漏一次；③prd-eval 出结构化 md+html 报告，自总结没有。2026-09-22 用户纠错（PRD-2026-031 手改后问"分析生成过程"，我自己总结了，用户问"为什么没有走prd-eval"）。

**How to apply:** 触发词"复盘/评价/生成过程怎么样/做得如何"出现时，先判断定稿状态：已定稿→直接 Skill(prd-eval)；未定稿→先问用户是否定稿，确认后跑，绝不自己顶上。相关：[[use-project-skills-not-manual-for-prd]]

**收尾两条铁律（2026-12-07 PRD-2026-041 用户两次追"为什么"）：**
1. **发布别加 --local-only**：`~/.claude/skills/prd-eval/reporting.json` 已配 mode=auto、团队空间 Uoa2cgEPnZCzTiBuL0vzH、授权"每次报告完成后自动同步无需逐次确认"。finalize_eval.py 直接跑就自动发团队空间；我手滑加 --local-only 跳了发布，被追"为什么没发团队空间"。
2. **章节要对齐历史详度，别因"需求简单"折叠**：报告要展开 逐条判定表（每条 CP 挂原文行号+置信）、证据备查、怎么走到终版的、待你确认/需求没提的、过程失误表、计分口径，不能只留三行账本汇总。简单需求 ≠ 可以省章节。我照 merge-template 精简骨架写被追"内容太少/章节少太多"，补齐后重发。
