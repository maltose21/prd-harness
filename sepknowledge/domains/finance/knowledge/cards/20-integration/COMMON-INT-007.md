---
schema_version: 1
id: COMMON-INT-007
type: integration
title: thinking-patterns-framework · M11…（2）
domain: common
tags:
- thinking-patterns-framework
- M11 依赖表模板
- common
- common:thinking-patterns-framework.md#M11 依赖表模板
summary: M11 依赖表模板
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#M11 依赖表模板
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#M11 依赖表模板
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 370
  legacy_end_line: 376
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M11…（2）

## 定义
M11 依赖表模板

## 结构
##### M11 依赖表模板
```
| 依赖系统 | 强/弱 | 依赖内容 | 对接人 | 确认状态 |
|---------|------|---------|-------|---------|
| [系统] | 强依赖 | [具体内容] | @XX | 已确认/待确认 |
```

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M11 依赖表模板` |
