---
schema_version: 1
id: SEP-INT-037
type: integration
title: jposMiddleware · responsibilities…（4）
domain: sep
tags:
- responsibilities
- TRD-批次4-jposMiddleware
- sep
- jposMiddleware:responsibilities#TRD-批次4-jposMiddleware
summary: '[TRD-批次4-jposMiddleware] - TRD-2025-Q2-32职责：jposMiddleware负责对外SDK/门面方法升级和分批发布观察，底层MyBeanColorService实现若在jifen-soa需跨仓确认。
  - TRD-2025-Q3-12职责：jposMiddleware负责流水展示…'
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/responsibilities.md#TRD-批次4-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jposMiddleware:responsibilities#TRD-批次4-jposMiddleware
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/responsibilities.md
  legacy_line: 23
  legacy_end_line: 30
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: jposMiddleware
  upstream: jposMiddleware
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · responsibilities…（4）

## 定义
[TRD-批次4-jposMiddleware] - TRD-2025-Q2-32职责：jposMiddleware负责对外SDK/门面方法升级和分批发布观察，底层MyBeanColorService实现若在jifen-soa需跨仓确认。 - TRD-2025-Q3-12职责：jposMiddleware负责流水展示…

## 结构
#### [TRD-批次4-jposMiddleware]

- TRD-2025-Q2-32职责：jposMiddleware负责对外SDK/门面方法升级和分批发布观察，底层MyBeanColorService实现若在jifen-soa需跨仓确认。
- TRD-2025-Q3-12职责：jposMiddleware负责流水展示口径的对外适配，隐藏规则不得改变底层账本事实。
- TRD-2025-Q3-余额汇总职责：jposMiddleware负责包装BeanQueryJsfFacade#queryUserBeanSummary入参、异常和返回。
- TRD-2025-其他-PC前后端分离职责：jposMiddleware负责PC前台与京豆核心之间的网关/JSF门面，不负责前台页面交互。
- TRD-2026-H1-6职责：jposMiddleware负责识别并替换老登录态调用方式，治理逾期风险按WQ规则提示业务方。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/responsibilities.md#TRD-批次4-jposMiddleware` |
