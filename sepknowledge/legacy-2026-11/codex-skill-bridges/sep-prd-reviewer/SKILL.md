---
name: sep-prd-reviewer
description: 积分商城 PRD 反向验证审查——在看不到 Writer 推理的独立上下文里，先把每条 PRD 主张拿到知识库核验（D1-D6）+ 按需求类型独立判思维完整性（D7 先落盘再对照 trace）+ 上游风险闭环（D8）+ 字段级/可开工度检查（D9），检测遗漏，输出 L0/L1/L2 结构化质量判定。是 draft-pipeline Phase 2b 的 Reviewer 角色（另一半是 sep-prd-writer）。只反向验证、只从 KB 事实工作，不写 PRD、不提新需求、不评文风。
when_to_use: |
  - draft-pipeline Phase 2b：Writer-Reviewer loop 的验证一环，验 v{round}.md 出 review-report-v{round}.md
  - 需要独立核验 PRD 主张对不对知识库、有没有遗漏、思维完整性够不够级时
context: fork
agent: Explore
effort: max
allowed-tools: ["Read", "Grep", "Glob"]
---

# sep-prd-reviewer — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-prd-reviewer/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
