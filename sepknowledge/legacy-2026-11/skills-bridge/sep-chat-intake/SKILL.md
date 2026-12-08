---
name: sep-chat-intake
description: |
  从外部对话截图、聊天记录文本、会议文档中提取业务知识并沉淀到项目知识库。
  当用户发送聊天截图、粘贴与他人的对话记录、提供会议纪要/沟通文档、说"记录一下"/"沉淀"/"提炼规则"时触发。
  不用于当前对话的总结（那是普通对话），不用于代码/UI截图分析，不用于PRD生成（那是/draft）。
when_to_use: |
  - 用户发送截图且内容是聊天对话（微信/飞书/钉钉/Slack等）
  - 用户粘贴多人对话文本（有明显的对话结构：人名+冒号+内容）
  - 用户说"把这个记下来"/"帮我沉淀"/"提炼一下里面的规则"并附带外部对话材料
  - 用户给出文档路径并说"从这里面提取知识"
  - 用户主动调用 /intake
  - 即使用户只发了截图没说别的，只要截图内容是对话且项目有知识库，也应主动询问是否要提取沉淀
effort: max
---

# sep-chat-intake — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-chat-intake/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
