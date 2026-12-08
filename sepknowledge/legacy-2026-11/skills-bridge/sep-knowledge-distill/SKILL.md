---
name: sep-knowledge-distill
description: 积分商城产品认知蒸馏的完整流程——材料准备 → AI 按模板提取（调 distill-extractor）→ PM 逐字段审核 → 确认后写入知识库并更新元数据。/distill 命令启动、或需要从代码分析/PRD/会议纪要/PM 口述中把产品认知沉淀进知识库时用。是含 PM 确认闸门的编排流程（提取本身是 distill-extractor），不做终版 PRD 采集（那是 knowledge-harvest）、不做代码事实自动同步（那是 /sync-core）。
when_to_use: |
  - /distill 命令启动，从原始材料蒸馏产品认知入库
  - 有 codegraph 产物/code-context/PRD/会议纪要/PM 口述/竞品/架构文档，要结构化沉淀到全局层/模块层/架构层
effort: max
---

# sep-knowledge-distill — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-knowledge-distill/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
