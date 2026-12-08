---
schema_version: 1
id: CLAIMFUND-RULE-018
type: business-rule
title: claim-fund · 业务规则
domain: claim-fund
tags:
- 业务规则
- claim-fund
- claim-fund:业务规则
summary: 业务规则 1. 认款需通过 XBP 审批系统审批 [来源:代码分析] 2. 认款有订单维度查询和详情查询两种模式 [来源:代码分析] 3. 幂等控制：同一笔业务不可重复提交 [来源:研发文档] 4. 一个认领单可关联多个订单（1:N关系）[来源:研发文档
  07-数据模型.md] 5. 该模块是 B 端/内部能力，用户…
confidence: tentative
source_refs:
- knowledge/product-facts/claim-fund.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:业务规则
  legacy_type: section
  legacy_path: product-facts/claim-fund.md
  legacy_line: 11
  legacy_end_line: 18
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务规则
  conclusion: 业务规则 1. 认款需通过 XBP 审批系统审批 [来源:代码分析] 2. 认款有订单维度查询和详情查询两种模式 [来源:代码分析] 3. 幂等控制：同一笔业务不可重复提交 [来源:研发文档] 4. 一个认领单可关联多个订单（1:N关系）[来源:研发文档
    07-数据模型.md] 5. 该模块是 B 端/内部能力，用户…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 业务规则

## 定义
业务规则 1. 认款需通过 XBP 审批系统审批 [来源:代码分析] 2. 认款有订单维度查询和详情查询两种模式 [来源:代码分析] 3. 幂等控制：同一笔业务不可重复提交 [来源:研发文档] 4. 一个认领单可关联多个订单（1:N关系）[来源:研发文档 07-数据模型.md] 5. 该模块是 B 端/内部能力，用户…

## 结构
#### 业务规则

1. 认款需通过 XBP 审批系统审批 [来源:代码分析]
2. 认款有订单维度查询和详情查询两种模式 [来源:代码分析]
3. 幂等控制：同一笔业务不可重复提交 [来源:研发文档]
4. 一个认领单可关联多个订单（1:N关系）[来源:研发文档 07-数据模型.md]
5. 该模块是 B 端/内部能力，用户无感知（仅跨境汇款场景）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/claim-fund.md#业务规则` |
