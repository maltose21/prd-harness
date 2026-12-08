---
name: sep-prd-thinking-extractor
description: 从已完成的 PRD 反向提取产品经理的"思维模式"——不是"决定了什么规则"，而是"如何思考需求"（拆分维度/描述颗粒度/边界治理/系统协同）。基于 M1-M17+M4a 思维模式和 7 元特征评估思维完整性，产出可晋升为思维框架骨架或好例子的增量素材。/extract-thinking、或用户想从 PRD 提炼可复用需求分析经验时用。只做思维分析，唯一写入是 PM 确认后回填思维框架文件；不写业务规则知识库（那是 /harvest）。
when_to_use: |
  - /extract-thinking，或说"提取思考模式/分析PRD思维/从PRD学习/PRD复盘/训练思维框架/优化需求维度"
  - 用新 PRD 持续校准已训练的积分商城思维框架，把前沿指针晋升为骨架/好例子
  - /draft 生成 PRD 时借 M1-M17 当检查清单确保思维不遗漏
effort: max
---

# sep-prd-thinking-extractor — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-prd-thinking-extractor/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
