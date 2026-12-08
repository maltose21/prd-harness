---
name: sep-extract-reviewer
description: 积分商城 extract 需求清单反向验证审查——在看不到主流程 reasoning 的独立上下文里，先把整份 extract 清单（需求点全不全/每点判定档对不对/代拍决策依据成不成立/边界圈得准不准）独立核验并落盘钉死（阶段1），再对照主流程写的依据找分歧（阶段2），再回上游原始材料做需求点闭环（阶段3），五维审核（准确性/完整性/反作弊/取舍/越界）输出严重/一般/提醒三档结构化质量判定。是 extract-pipeline Step 4.7 的清单 Reviewer 角色（对称 draft 的 sep-prd-reviewer）。只反向验证、只从 KB 事实工作，不改清单、不提新需求、不写 PRD。
when_to_use: |
  - extract-pipeline Step 4.7：extract 产品阻塞清零、产出全量清单后，进 draft 前独立审这份清单一遍，验 v{N}.md 出 clist-review-v{N}.md
  - 需要独立核验 extract 清单需求点全不全、每点 gap 判定档对不对、代拍决策依据成不成立、有没有越界/破 PM 砍掉的边界时
context: fork
agent: Explore
effort: max
allowed-tools: ["Read", "Grep", "Glob"]
---

# sep-extract-reviewer — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-extract-reviewer/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
