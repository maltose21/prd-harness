---
schema_version: 1
id: SHOPPINGBEANS-INT-008
type: integration
title: admin.shoppingbeans.jd.local · ca…（8）
domain: shoppingbeans
tags:
- capabilities
- C5. PIN待领取与订单批量查询
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#C5. PIN待领取与订单批量查询
summary: C5. PIN待领取与订单批量查询 - 业务说明：支持按PIN查询待领取京豆总数，以及按订单号批量查询京豆数量和领取状态；批量查询复用订单发豆详情能力并进行多线程聚合。（来源:TRD-2025-Q2-23-PIN待领取豆+TRD-2025-Q2-30-批量订单查京豆,代码已验证ShoppingBeansManualC…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C5. PIN待领取与订单批量查询
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#C5. PIN待领取与订单批量查询
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 49
  legacy_end_line: 54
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

# admin.shoppingbeans.jd.local · ca…（8）

## 定义
C5. PIN待领取与订单批量查询 - 业务说明：支持按PIN查询待领取京豆总数，以及按订单号批量查询京豆数量和领取状态；批量查询复用订单发豆详情能力并进行多线程聚合。（来源:TRD-2025-Q2-23-PIN待领取豆+TRD-2025-Q2-30-批量订单查京豆,代码已验证ShoppingBeansManualC…

## 结构
##### C5. PIN待领取与订单批量查询

- 业务说明：支持按PIN查询待领取京豆总数，以及按订单号批量查询京豆数量和领取状态；批量查询复用订单发豆详情能力并进行多线程聚合。（来源:TRD-2025-Q2-23-PIN待领取豆+TRD-2025-Q2-30-批量订单查京豆,代码已验证ShoppingBeansManualCollectServiceImpl.getManualCollectNumber/ShoppingBeansRpcServiceImpl.queryOrderSendBeansList）
- upstream：首页/我的京豆等展示入口、订单列表批量展示入口。（来源:TRD-2025-Q2-23-PIN待领取豆系分+TRD-其他-我京文案展示优化,业务描述未代码确认）
- downstream：手动领取订单明细、订单发豆详情、HBase历史发豆明细、京豆交易流水查询。（来源:TRD-2025-Q2-23-PIN待领取豆系分,代码已验证ManualCollectServiceImpl.getOrderJpeasDetail）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C5. PIN待领取与订单批量查询` |
