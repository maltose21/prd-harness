---
name: sep-language-compliance
description: 独立核验 PRD 是否纯业务语言、零技术术语——重点抓 grep 硬拦截漏掉的"业务伪装型"软技术表达（如"调用链路""异步回调""降级兜底"）。是 deliver Phase 3 两维验证中管"语言干不干净"的一维。只判语言合规，不判结构完整（那是 completeness-checker）、不改 PRD。
when_to_use: |
  - deliver-pipeline Phase 3：与 completeness-checker 并行做交付版 PRD 的 2 维精简验证
  - draft/deliver 需要二次复核 PRD 是否残留技术术语（尤其中文伪装的技术概念）时
context: fork
agent: Explore
effort: max
allowed-tools: ["Read", "Grep"]
---

# sep-language-compliance — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-language-compliance/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
