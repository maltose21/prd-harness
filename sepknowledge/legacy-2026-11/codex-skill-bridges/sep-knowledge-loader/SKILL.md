---
name: sep-knowledge-loader
description: 按查询/需求关键词识别涉及哪些积分商城模块，加载对应知识文件，返回按层标记的结构化上下文（代码来源事实 vs 学习/产品层）。这是 /ask、/extract、/design、/draft、/prototype 的知识加载引擎，纯加载不分析、不判归属（判归属是 architecture-mapper）、不写知识库。
when_to_use: |
  - /ask 命令：回答积分商城业务问题前，先加载相关知识
  - /extract 启动：先加载全局、模块、learned-rules、product-scope、gap 判定、思维框架与架构上下文，供 Phase 0/1 判定
  - /design 启动：先加载 gap 判定、失效模式、架构/code-context，供五段证据链查证
  - /draft 启动：加载全局、相关模块、product-scope、gap 判定、思维框架、PRD 标准、来源标注与业务语言指南，供 PRD 分析和写作
  - /prototype 启动：加载 frontend-context、design-tokens 与 capability-graph 入口锚
  - 用户粘贴需求文本待分析，或指定"本次涉及兑换模块"
  - 涉及跨仓关系/系统边界/前后端影响面，需加载架构与能力贯通线文件
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep"]
---

# sep-knowledge-loader — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-knowledge-loader/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
