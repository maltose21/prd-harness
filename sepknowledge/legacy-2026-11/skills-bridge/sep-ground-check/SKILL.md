---
name: sep-ground-check
description: 积分商城知识库健康检查——8 维度扫文件完整性、架构目录、_meta 元数据、格式规范、内容质量、过期、图谱一致性（断链/孤立/断裂代码链）、关联触发规则（循环/矛盾/过期），出健康报告。/ground-check 命令、新 session 开始、或季度回顾时用。只做知识库自身的健康体检，不校验 PRD（那是 sep-prd-reviewer/completeness-checker）、不写入或修复（只报告+建议）。
when_to_use: |
  - /ground-check 命令，或新 session 开始时体检知识库
  - 季度回顾、或怀疑知识库有缺文件/过期/图谱断链/格式不规范时
  - 大批量知识写入后，核对 graph.md 与 business-rules.md 是否一致
effort: max
---

# sep-ground-check — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-ground-check/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
