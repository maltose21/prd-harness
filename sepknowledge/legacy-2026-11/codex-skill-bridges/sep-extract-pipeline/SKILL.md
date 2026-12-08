---
name: sep-extract-pipeline
description: 积分商城 PRD Phase 1 需求提取的迭代收敛执行指引。从需求材料提取需求点+改动点+问题点，先证伪后建构、按类型路由因子、过 gap 判定闸（要不要走 /design）+自决优先闸+越界过滤，PM 回答后重新分析，循环到产品阻塞收敛。/extract 命令启动时用。不写 PRD 正文（那是 /draft）、不做技术方案（那是 /design）、不写知识库。
when_to_use: |
  - /extract 命令启动，进入 Phase 1 需求提取
  - PM 带上一轮问题清单的回答回来，需要重新分析、更新需求点、检测新问题、收敛迭代
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite", "Skill"]
---

# sep-extract-pipeline — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-extract-pipeline/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
