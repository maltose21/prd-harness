---
name: sep-deliver-pipeline
description: 积分商城 PRD Phase 3 交付版生成的强制执行流程。从 draft 收敛版裁剪出**默认极简**交付版（去分析过程/溯源标注，一件事只讲一次，除背景+功能外章节按需）——§3A 交互与页面仅在"新增页面/控件"时才写并过 hook 真图闸（复用现有UI/纯后端不写），字段级规格与下游可开工度自检（L1-7/L1-8），出 md + Word 双版（pandoc 转、原型图自动嵌入），再跑语言合规+结构完整 2 维验证。/deliver 命令启动时用。前置是 draft PM 纠错清零、Reviewer >= L1。不做需求提取/PRD 写作/原型渲染，不写知识库（收尾仅提示 /harvest）。
when_to_use: |
  - /deliver 命令启动，进入 Phase 3 交付版裁剪，前置是 draft 阶段收敛到 L1 以上
  - 需要把冗长的 draft PRD 裁剪成给产研评审的简洁交付版
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite", "Skill"]
---

# sep-deliver-pipeline — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-deliver-pipeline/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
