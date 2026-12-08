---
name: sep-chat-parser
description: 把原始对话材料（截图/文档/粘贴文本）解析成结构化知识条目——每条带类型、可信度、说话人、原文引用、仓库归属。这是 /intake 与 chat-intake 的解析引擎，由它们按名调用；不做知识库写入（那是 chat-intake），不分析代码/UI 截图，不总结当前对话。
when_to_use: |
  - sep-chat-intake skill 或 /intake 命令传入原始对话材料，需要先结构化
  - 用户直接说"从这段对话里提取知识条目"并附了对话材料
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep", "Glob"]
---

# sep-chat-parser — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-chat-parser/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
