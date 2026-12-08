---
name: sep-knowledge-harvest
description: 从已确认终版 PRD + 同一 PRD 工作区过程证据包采集知识并沉淀入库——以 deliver/final.md 判定最终口径，以 draft/design/extract/prototype/review 证据补来源和置信度，提取业务规则/术语/决策记录/架构决策，去重冲突检测，PM 确认后按 [arch:] 归属标注写入知识库。/harvest 命令、或 PRD 通过评审确认终版后用。只接受终版 PRD（拒绝草稿/评审中版本），不从纯对话替代终版（那是 chat-intake），不从原始材料蒸馏替代终版（那是 knowledge-distill）。
when_to_use: |
  - /harvest 命令启动，PRD 已通过评审确认为终版
  - deliver 生成并经确认 final.md 后，把本次 PRD 的已确认业务规则/术语/决策/架构决策沉淀入库
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite"]
---

# sep-knowledge-harvest — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-knowledge-harvest/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
