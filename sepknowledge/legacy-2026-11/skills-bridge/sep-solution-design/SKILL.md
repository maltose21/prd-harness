---
name: sep-solution-design
description: 积分商城 PRD Phase 2.5 技术方案设计执行指引。走"现状→gap→改造→影响面→验证"五段证据链，codegraph 实锤打底、每个技术判断标 [from:] 来源、查不到诚实标盲区，再过干净 subagent 两阶段对抗（查产出物+查思考过程），产出供产研评审的方案草案。/design 命令启动时用，且仅对 extract Step 4.5 判定为"要改底层"的需求点。不对"复用/配置"需求点执行（防过度设计）、不生成代码、不进 PRD 正文、不写知识库。
when_to_use: |
  - /design 命令启动，且该需求点被 extract Step 4.5 判为"要改底层"（数据模型/接口/新服务 gap 真实存在）
  - 需要把评审起点从"白纸"推到"带方案+带影响面+带风险"的方案草案
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite"]
---

# sep-solution-design — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-solution-design/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
