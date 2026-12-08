---
name: sep-prd-writer
description: 积分商城 PRD 前向构建写手——把 extract 产出+知识库变成结构化、知识接地的 PRD 草稿：知识优先解析（追问前先过多层知识接地）、按需求类型路由思维骨架、逐条溯源标注、写完自洽性自检。是 draft-pipeline Phase 2b 的 Writer 角色（另一半是 sep-prd-reviewer）。只前向构建、不自查对知识库的正确性（那是 reviewer 的活）、不做交付版裁剪（那是 deliver）。
when_to_use: |
  - draft-pipeline Phase 2b：Writer-Reviewer loop 的写作一环，产出 v{round}.md + v{round}.reasoning.md
  - 收到 sep-prd-reviewer 的 Review Report 后，按 finding 定点修正、重出下一版
context: fork
agent: general-purpose
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite"]
---

# sep-prd-writer — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-prd-writer/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
