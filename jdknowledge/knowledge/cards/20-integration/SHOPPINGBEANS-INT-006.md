---
schema_version: 1
id: SHOPPINGBEANS-INT-006
type: integration
title: admin.shoppingbeans.jd.local · ca…（6）
domain: shoppingbeans
tags:
- capabilities
- C3. 多倍返活动管理与预返
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#C3. 多倍返活动管理与预返
summary: C3. 多倍返活动管理与预返 - 业务说明：支持多倍返活动创建、编辑、查询、SKU生效查询、业务ID批量追加、文件处理、缓存刷新与购物车/商详预返计算。（来源:TRD-2025-Q2-16-多倍返上线+TRD-2025-Q2-26-多倍返商家后台接口,代码已验证ShoppingBeansRebateServiceIm…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C3. 多倍返活动管理与预返
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#C3. 多倍返活动管理与预返
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 37
  legacy_end_line: 42
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  upstream: admin.shoppingbeans.jd.local
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · ca…（6）

## 定义
C3. 多倍返活动管理与预返 - 业务说明：支持多倍返活动创建、编辑、查询、SKU生效查询、业务ID批量追加、文件处理、缓存刷新与购物车/商详预返计算。（来源:TRD-2025-Q2-16-多倍返上线+TRD-2025-Q2-26-多倍返商家后台接口,代码已验证ShoppingBeansRebateServiceIm…

## 结构
##### C3. 多倍返活动管理与预返

- 业务说明：支持多倍返活动创建、编辑、查询、SKU生效查询、业务ID批量追加、文件处理、缓存刷新与购物车/商详预返计算。（来源:TRD-2025-Q2-16-多倍返上线+TRD-2025-Q2-26-多倍返商家后台接口,代码已验证ShoppingBeansRebateServiceImpl/RebatePredictPointsHandler）
- upstream：京豆运营平台、商家后台、购物车/商详预返调用方。（来源:TRD-2025-Q2-16-多倍返依赖项+TRD-2025-Q2-29-商详屏蔽返豆信息,业务描述未代码确认）
- downstream：活动规则库、活动业务数据表、活动文件日志、JSS文件、审批回调MQ、binlake缓存同步、预返扩展点。（来源:TRD-2025-Q2-16-配置文件,代码已验证RebateActivityFileProcessWorkServiceImpl/RebateActivityRefreshCacheWorkServiceImpl）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C3. 多倍返活动管理与预返` |
