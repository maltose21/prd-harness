---
schema_version: 1
id: SHOPPINGBEANS-INT-013
type: integration
title: admin.shoppingbeans.jd.local · ca…（13）
domain: shoppingbeans
tags:
- capabilities
- C10. 七鲜/买菜指定豆池发豆
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#C10. 七鲜/买菜指定豆池发豆
summary: C10. 七鲜/买菜指定豆池发豆 - 业务说明：七鲜与主站买菜订单通过“查询指定订单完成时应返豆数”获取应发豆数和豆池参数，发豆worker读取订单任务中的豆池信息进行指定豆池发放。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）
  - upstream：七鲜/买菜订单识别、指定订单返豆数查…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C10. 七鲜/买菜指定豆池发豆
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#C10. 七鲜/买菜指定豆池发豆
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 79
  legacy_end_line: 83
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

# admin.shoppingbeans.jd.local · ca…（13）

## 定义
C10. 七鲜/买菜指定豆池发豆 - 业务说明：七鲜与主站买菜订单通过“查询指定订单完成时应返豆数”获取应发豆数和豆池参数，发豆worker读取订单任务中的豆池信息进行指定豆池发放。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认） - upstream：七鲜/买菜订单识别、指定订单返豆数查…

## 结构
##### C10. 七鲜/买菜指定豆池发豆

- 业务说明：七鲜与主站买菜订单通过“查询指定订单完成时应返豆数”获取应发豆数和豆池参数，发豆worker读取订单任务中的豆池信息进行指定豆池发放。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）
- upstream：七鲜/买菜订单识别、指定订单返豆数查询能力。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）
- downstream：`order_jpeas_task` 豆池参数、发豆worker、发豆监控和异常记录；七鲜/买菜订单不写入 `order_jpeas_mq`。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C10. 七鲜/买菜指定豆池发豆` |
