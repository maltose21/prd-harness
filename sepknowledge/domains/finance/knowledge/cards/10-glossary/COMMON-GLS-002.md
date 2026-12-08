---
schema_version: 1
id: COMMON-GLS-002
type: glossary
title: 'prd-standard · L0-3: 零技术术语'
domain: common
tags:
- prd-standard
- 'L0-3: 零技术术语'
- common
- 'common:prd-standard.md#L0-3: 零技术术语'
summary: 'L0-3: 零技术术语'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L0-3: 零技术术语'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 180
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L0-3: 零技术术语'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 43
  legacy_end_line: 48
  last_verified_basis: legacy_index_generated_at
  term: 'prd-standard · L0-3: 零技术术语'
  scope: common
  primary_field: 'common:prd-standard.md#L0-3: 零技术术语'
  formula_field: 不适用
code_refs: []
gaps:
- 边界
---

# prd-standard · L0-3: 零技术术语

## 定义
##### L0-3: 零技术术语
- **规则**：PRD 正文不含 Java 类名/对象名、HTTP 状态码、数据库表名、接口/中间件协议词
- **验证方式**：regex 匹配 (CamelCase+Service/Strategy/DAO/DTO/VO/Facade/Provider/Task/Job 等, HTTP \d{3}, `*_order`/`*_task`/`*_batch` 等 snake_case 表名, /api/xxx, MQ/RPC/JSF/Redis 等实现词)
- **边界条件**：§6 待产研讨论也只能写业务后果/处理规则；技术证据放 design/gap-evidence/reasoning，不进 PRD 正文
- **不满足时**：返回 Writer 替换为业务语言

禁用说法：不使用脱离上述来源语境的同义简称替代本术语。

## 结构
| 键 | 值 |
|---|---|
| term | prd-standard · L0-3: 零技术术语 |
| scope | common |
| primary_field | `common:prd-standard.md L0-3: 零技术术语` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L0-3: 零技术术语` |
