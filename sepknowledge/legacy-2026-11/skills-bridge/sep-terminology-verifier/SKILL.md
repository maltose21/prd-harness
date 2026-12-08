---
name: sep-terminology-verifier
description: 独立核验 PRD 术语一致性——对照术语表查术语定义是否一致、同义词是否混用（兑换vs换购、积分vs京豆）、系统归属是否准确。是 PRD 并行验证维度之一。只判术语，不判技术术语残留（那是 language-compliance）、不判结构完整（那是 completeness-checker）、不改 PRD。
when_to_use: |
  - draft/deliver 需要独立术语核验时启用
  - PRD 里疑似术语混用、新术语未入库、能力归错系统，需要对着术语表+能力图独立判定
context: fork
agent: Explore
effort: max
allowed-tools: ["Read", "Grep"]
---

# sep-terminology-verifier — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-terminology-verifier/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
