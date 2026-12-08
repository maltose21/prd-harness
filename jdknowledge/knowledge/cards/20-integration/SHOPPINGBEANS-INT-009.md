---
schema_version: 1
id: SHOPPINGBEANS-INT-009
type: integration
title: admin.shoppingbeans.jd.local · ca…（9）
domain: shoppingbeans
tags:
- capabilities
- C6. 青绿减碳/异业返分
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#C6. 青绿减碳/异业返分
summary: C6. 青绿减碳/异业返分 - 业务说明：支持青绿减碳豆池、无礼盒美妆订单识别、青绿积分计算、发放、退款扣回和ACF发豆类型落账。（来源:TRD-2025-Q1-09-青绿减碳开豆池+TRD-2025-Q3-13-青绿返分设计,代码已验证OrderGreenCalcTaskServiceImpl/OrderGreen…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C6. 青绿减碳/异业返分
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#C6. 青绿减碳/异业返分
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 55
  legacy_end_line: 60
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

# admin.shoppingbeans.jd.local · ca…（9）

## 定义
C6. 青绿减碳/异业返分 - 业务说明：支持青绿减碳豆池、无礼盒美妆订单识别、青绿积分计算、发放、退款扣回和ACF发豆类型落账。（来源:TRD-2025-Q1-09-青绿减碳开豆池+TRD-2025-Q3-13-青绿返分设计,代码已验证OrderGreenCalcTaskServiceImpl/OrderGreen…

## 结构
##### C6. 青绿减碳/异业返分

- 业务说明：支持青绿减碳豆池、无礼盒美妆订单识别、青绿积分计算、发放、退款扣回和ACF发豆类型落账。（来源:TRD-2025-Q1-09-青绿减碳开豆池+TRD-2025-Q3-13-青绿返分设计,代码已验证OrderGreenCalcTaskServiceImpl/OrderGreenJpeasTaskWorkServiceImpl/RefundGreenTaskWorkServiceImpl）
- upstream：订单完成MQ、退款完成MQ、青绿商品/服务选择信息、豆池配置。（来源:TRD-2025-Q2-2-青绿减碳三期+TRD-2025-Q3-13-青绿返分上线,业务描述未代码确认）
- downstream：青绿发放/扣回台账、ACF台账、青绿HBase防重与明细表、积分池余额查询接口。（来源:TRD-2025-Q2-2-青绿减碳三期+TRD-2025-Q4-青绿HBase迁移,代码已验证HbaseWorkService）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C6. 青绿减碳/异业返分` |
