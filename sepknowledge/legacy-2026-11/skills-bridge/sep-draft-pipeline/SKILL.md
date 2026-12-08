---
name: sep-draft-pipeline
description: 积分商城 PRD Phase 2 产品级 PRD 的迭代收敛执行指引。7 层知识接地 → 功能点蓝图 → 能力贯通线拼装 → Writer-Reviewer loop（sep-prd-writer 写、sep-prd-reviewer 独立验，L0/L1/L2 分层质量，3 轮不收敛走降级不阻塞）→ PM 审阅。/draft 命令启动时用。前置是 extract 阶段唯一当场问题已回答，或已按自决闸列出代拍决策。不做需求提取（那是 /extract）、不出技术方案（那是 /design）、不做交付版裁剪（那是 /deliver）。
when_to_use: |
  - /draft 命令启动，进入 Phase 2 产品 PRD 生成，前置是 extract 阶段唯一 [产品] 当场问题已回答，或其余事项已按自决闸代拍
  - PM 对 draft 版本纠错后，重新进入 Writer-Reviewer loop 收敛
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite", "Skill"]
---

# sep-draft-pipeline — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-draft-pipeline/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
