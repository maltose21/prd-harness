---
name: sep-question-router
description: 先过"自决优先闸"（UX/交互决策、有代码事实能查的、知识库已有定论——都不问人，产品自己拍或去查），过不了闸的歧义问题再路由到正确干系人（产品/业务/研发/产研/架构决策）。extract 生成待确认追问、或用户问"这个该问谁"时用。
when_to_use: |
  - extract 阶段（需求提取/追问生成）产出需要分派的歧义问题
  - 任何在写入 PRD 前产出追问清单的步骤，先过自决闸再路由
  - 用户显式问"这个问题该问谁"
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep"]
---

# sep-question-router — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-question-router/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
