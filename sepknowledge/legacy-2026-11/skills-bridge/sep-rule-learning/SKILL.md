---
name: sep-rule-learning
description: 从当前对话（PM 确认/纠正/决策/补充/关联信号）+ 批扫 design reasoning 的未收敛🔁候选中提取可复用业务规则，分类路由、PM 确认后写入知识库，写完自动触发 rule-graduation 晋升检查。/learn 命令、PRD 分析 session 结束、或用户说"记住这条规则"时用。从对话/文件提取规则（不从外部聊天截图，那是 chat-intake；不从终版 PRD，那是 /harvest）。
when_to_use: |
  - /learn 命令，或 PRD 分析 session 结束时沉淀本轮 PM 确认的规则
  - 用户明确说"记住这条/别再这样/以后涉及X要Y"，需要固化成规则
  - 批扫 design 方案未收敛落盘的🔁规则候选，回流沉淀
effort: max
---

# sep-rule-learning — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-rule-learning/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
