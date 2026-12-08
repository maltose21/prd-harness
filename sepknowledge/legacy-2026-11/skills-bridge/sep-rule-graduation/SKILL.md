---
name: sep-rule-graduation
description: 规则生命周期晋升检查——沿四级路径（auto-memory → learned-rules → common/rules/*.local.md → AGENTS.md/CLAUDE.md）扫达标规则，把重复纠正/高频引用的规则建议晋升到更强制的层级，每级都要 PM 确认。/learn 写入规则后自动触发。只做晋升判定+建议，不提取新规则（那是 rule-learning）、不自动执行晋升。
when_to_use: |
  - /learn 命令写入规则后自动触发晋升检查
  - 需要检查 auto-memory 里的重复纠正、learned-rules 里的高频规则是否该晋升
  - PM 主动说"这条规则该升为全局原则"
effort: max
---

# sep-rule-graduation — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-rule-graduation/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
