---
schema_version: 1
id: SHOPPINGBEANS-INT-010
type: integration
title: admin.shoppingbeans.jd.local · ca…（10）
domain: shoppingbeans
tags:
- capabilities
- C7. 发豆计费过滤与逆向扣回
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#C7. 发豆计费过滤与逆向扣回
summary: C7. 发豆计费过滤与逆向扣回 - 业务说明：支持施坦威等特殊计费场景按门店、订单类型与sendpay组合过滤发豆计费，同时保持正向发豆与退款逆向扣回逻辑一致。（来源:TRD-2025-Q2-10-施坦威计费最终版,代码已验证BillingServiceImpl.billing/RefundAccountTaskWo…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C7. 发豆计费过滤与逆向扣回
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#C7. 发豆计费过滤与逆向扣回
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 61
  legacy_end_line: 66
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

# admin.shoppingbeans.jd.local · ca…（10）

## 定义
C7. 发豆计费过滤与逆向扣回 - 业务说明：支持施坦威等特殊计费场景按门店、订单类型与sendpay组合过滤发豆计费，同时保持正向发豆与退款逆向扣回逻辑一致。（来源:TRD-2025-Q2-10-施坦威计费最终版,代码已验证BillingServiceImpl.billing/RefundAccountTaskWo…

## 结构
##### C7. 发豆计费过滤与逆向扣回

- 业务说明：支持施坦威等特殊计费场景按门店、订单类型与sendpay组合过滤发豆计费，同时保持正向发豆与退款逆向扣回逻辑一致。（来源:TRD-2025-Q2-10-施坦威计费最终版,代码已验证BillingServiceImpl.billing/RefundAccountTaskWorkServiceImpl.sendDeductMqMessage）
- upstream：订单完成流程、退款完成流程、计费消息发送链路。（来源:TRD-2025-Q2-10-施坦威计费系分,业务描述未代码确认）
- downstream：计费MQ、DUCC不计费过滤配置、商家退款送豆费处理口径。（来源:TRD-2025-Q1-14-超13月退款+TRD-2025-Q2-10-施坦威计费最终版,代码已验证BillingServiceImpl.billing）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C7. 发豆计费过滤与逆向扣回` |
