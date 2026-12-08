---
schema_version: 1
id: SHOPPINGBEANS-INT-011
type: integration
title: admin.shoppingbeans.jd.local · ca…（11）
domain: shoppingbeans
tags:
- capabilities
- C8. DongSchedule治理与历史清理
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#C8. DongSchedule治理与历史清理
summary: C8. DongSchedule治理与历史清理 - 业务说明：购物返利worker接入DongSchedule后，覆盖订单计算、写账、退款写账、不返豆原因历史清理、消息防重历史清理和积压扫描治理。（来源:TRD-2025-Q4-不返豆历史删除系分+TRD-2026-H2-13-购物返利worker积压上线,代码已验证…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C8. DongSchedule治理与历史清理
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#C8. DongSchedule治理与历史清理
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 67
  legacy_end_line: 72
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

# admin.shoppingbeans.jd.local · ca…（11）

## 定义
C8. DongSchedule治理与历史清理 - 业务说明：购物返利worker接入DongSchedule后，覆盖订单计算、写账、退款写账、不返豆原因历史清理、消息防重历史清理和积压扫描治理。（来源:TRD-2025-Q4-不返豆历史删除系分+TRD-2026-H2-13-购物返利worker积压上线,代码已验证…

## 结构
##### C8. DongSchedule治理与历史清理

- 业务说明：购物返利worker接入DongSchedule后，覆盖订单计算、写账、退款写账、不返豆原因历史清理、消息防重历史清理和积压扫描治理。（来源:TRD-2025-Q4-不返豆历史删除系分+TRD-2026-H2-13-购物返利worker积压上线,代码已验证OrderTaskWorkServiceImpl/OrderAccountTaskWorkServiceImpl/RefundAccountTaskWorkServiceImpl/CalcFilterReasonLogCleanupJob）
- upstream：DongSchedule调度中心、线上积压监控、worker常驻任务参数。（来源:TRD-2026-H2-13-购物返利worker积压系分,业务描述未代码确认）
- downstream：订单完成防重表、退款完成防重表、购物不返豆原因记录表、DongLog和积压关键字监控。（来源:TRD-2025-Q4-购物不返豆原因记录表系分+TRD-2026-H2-13-购物返利worker积压上线,代码已验证DuccWorkerConfig/CalcFilterReasonLogCleanupJob）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C8. DongSchedule治理与历史清理` |
