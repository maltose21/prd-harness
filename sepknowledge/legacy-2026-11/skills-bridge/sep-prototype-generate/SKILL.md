---
name: sep-prototype-generate
description: |
  基于 PRD + 前端设计规范生成"像京东积分商城真实界面"的可视化原型 HTML。
  当用户说"做原型"、"出个原型"、"画个页面"、"生成界面"、"prototype"、"高保真"，或给定一份 PRD 说要可视化时触发。
  产物是自包含 HTML，落 docs/prototypes/<PRD-id>/，不写知识库（延续原则 #13 PRD 阶段产物与知识分离）。
  不用于知识沉淀（那是 /harvest），不用于 PRD 文本生成（那是 /draft、/deliver）。
when_to_use: |
  - 用户有一份 PRD（或功能点描述），想看成品长什么样
  - 用户说"做原型/出原型/画页面/高保真/可视化一下"
  - 评审前要给产研看交互，或汇报前要给业务方/领导看"像真的"的界面
  - 主动调用 /prototype
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite"]
---

# sep-prototype-generate — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-prototype-generate/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
