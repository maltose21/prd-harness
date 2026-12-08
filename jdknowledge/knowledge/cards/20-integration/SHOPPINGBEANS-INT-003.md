---
schema_version: 1
id: SHOPPINGBEANS-INT-003
type: integration
title: admin.shoppingbeans.jd.local · ca…（3）
domain: shoppingbeans
tags:
- capabilities
- C2. 商业化积分查询
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#C2. 商业化积分查询
summary: C2. 商业化积分查询 - 业务说明：异步查询 SKU 商业化积分并支持订单发豆列表查询。 - upstream： - 外部 RPC 调用方 - downstream： - 商品/SKU 积分配置 - 手工采集服务
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C2. 商业化积分查询
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#C2. 商业化积分查询
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 18
  legacy_end_line: 27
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

# admin.shoppingbeans.jd.local · ca…（3）

## 定义
C2. 商业化积分查询 - 业务说明：异步查询 SKU 商业化积分并支持订单发豆列表查询。 - upstream： - 外部 RPC 调用方 - downstream： - 商品/SKU 积分配置 - 手工采集服务

## 结构
##### C2. 商业化积分查询

- 业务说明：异步查询 SKU 商业化积分并支持订单发豆列表查询。
- upstream：
- 外部 RPC 调用方
- downstream：
- 商品/SKU 积分配置
- 手工采集服务

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C2. 商业化积分查询` |
