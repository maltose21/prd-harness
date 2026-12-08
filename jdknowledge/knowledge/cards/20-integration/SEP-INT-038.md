---
schema_version: 1
id: SEP-INT-038
type: integration
title: jposMiddleware · responsibilities…（5）
domain: sep
tags:
- responsibilities
- TRD-批次6-jposMiddleware
- sep
- jposMiddleware:responsibilities#TRD-批次6-jposMiddleware
summary: '[TRD-批次6-jposMiddleware] - TRD-2026-其他京喜迁移DUCC要求pop应用接入DUCC，并在 applicationContext.xml 引入 spring-config-ducc.xml
  ，支持dbconfig与DUCC配置中间件随时切换；jposMiddleware职责是中间层配…'
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/responsibilities.md#TRD-批次6-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jposMiddleware:responsibilities#TRD-批次6-jposMiddleware
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/responsibilities.md
  legacy_line: 31
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: jposMiddleware
  upstream: jposMiddleware
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · responsibilities…（5）

## 定义
[TRD-批次6-jposMiddleware] - TRD-2026-其他京喜迁移DUCC要求pop应用接入DUCC，并在 applicationContext.xml 引入 spring-config-ducc.xml ，支持dbconfig与DUCC配置中间件随时切换；jposMiddleware职责是中间层配…

## 结构
#### [TRD-批次6-jposMiddleware]

- TRD-2026-其他京喜迁移DUCC要求pop应用接入DUCC，并在`applicationContext.xml`引入`spring-config-ducc.xml`，支持dbconfig与DUCC配置中间件随时切换；jposMiddleware职责是中间层配置承接和灰度切换，不改变底层账本规则(来源:TRD-2026-其他-京喜迁移ducc)。
- TRD-2025-Q2-25客服工作台升HTTPS涉及官方客服工作台嵌入页面从HTTP同步支持HTTPS；若JPOS中间层暴露给客服工作台的页面或接口仍为HTTP，需归为兼容治理风险，而非新增京豆业务能力(来源:TRD-2025-Q2-25-客服工作台https,业务描述未代码确认)。
- TRD-2025-Q3-1 app英文版涉及流水文案查询接口按语言标返回文案；jposMiddleware如作为门面适配层，职责是透传语言标和返回展示文案，不负责翻译任务落库(来源:TRD-2025-Q3-1-app英文版设计,业务描述未代码确认)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/responsibilities.md#TRD-批次6-jposMiddleware` |
