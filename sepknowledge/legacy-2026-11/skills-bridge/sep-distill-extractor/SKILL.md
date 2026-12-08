---
name: sep-distill-extractor
description: 从原始材料按蒸馏模板提取结构化产品知识——每条标来源、区分 [AI提取]/[待PM补充]、绝不编造、纯业务语言。是 /distill 与 /sync-core 代码事实提取的提取引擎。不做 PM 审核（那是 knowledge-distill 流程）、不写知识库（提取完由上游落库）。
when_to_use: |
  - /distill 命令：用户带文档/会议纪要/需求规格要求提取知识入库
  - /sync-core：从 release 分支源码提取代码事实（枚举/状态机/策略路由/数据模型/调用链/幂等键/扣减顺序），标 [from:代码]
  - 用户提供产品文档/业务规格，要求结构化提取知识条目
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep", "Bash"]
---

# sep-distill-extractor — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-distill-extractor/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
