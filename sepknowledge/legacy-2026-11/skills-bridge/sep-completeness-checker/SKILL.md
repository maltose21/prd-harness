---
name: sep-completeness-checker
description: 独立核对 PRD 的结构完整性——必备章节、每个功能点的验收标准/边界/异常、追问路由标签、draft 溯源置信度、交付裁剪洁净度、隐式关联提醒；用于 deliver 时按交付版模板核对且不要求来源标注。是 deliver Phase 3 两维验证中管"结构齐不齐"的一维。只判结构完整性，不判语言合规（那是 language-compliance）、不改 PRD。
when_to_use: |
  - deliver-pipeline Phase 3：与 language-compliance 并行做交付版 PRD 的 2 维精简验证
  - draft/deliver 需要独立核对 PRD 结构是否有缺章节、缺验收标准、漏路由、漏隐式关联时
context: fork
agent: Explore
effort: max
allowed-tools: ["Read", "Grep"]
---

# sep-completeness-checker — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-completeness-checker/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
