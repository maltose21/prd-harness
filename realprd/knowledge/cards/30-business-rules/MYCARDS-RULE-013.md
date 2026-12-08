---
schema_version: 1
id: MYCARDS-RULE-013
type: business-rule
title: my-cards · 业务流程
domain: my-cards
tags:
- 业务流程
- my-cards
- my-cards:业务流程
summary: 业务流程 卡查看流程 ：进入"我的卡包" → 查汇总 → 选择卡类型 → 查列表（分页）→ 点击卡 → 查详情 充值流程 ：查充值档位 → 选择档位 → 提交充值 → 跳转支付 膨胀金转充流程 ：查询膨胀金 → 签署协议 →
  申请转充值 → 异步处理（冻结→预占→下单→解冻）
confidence: tentative
source_refs:
- knowledge/product-facts/my-cards.md#业务流程
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:业务流程
  legacy_type: section
  legacy_path: product-facts/my-cards.md
  legacy_line: 23
  legacy_end_line: 30
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务流程
  conclusion: 业务流程 卡查看流程 ：进入"我的卡包" → 查汇总 → 选择卡类型 → 查列表（分页）→ 点击卡 → 查详情 充值流程 ：查充值档位 → 选择档位 → 提交充值 → 跳转支付 膨胀金转充流程 ：查询膨胀金 → 签署协议
    → 申请转充值 → 异步处理（冻结→预占→下单→解冻）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 业务流程

## 定义
业务流程 卡查看流程 ：进入"我的卡包" → 查汇总 → 选择卡类型 → 查列表（分页）→ 点击卡 → 查详情 充值流程 ：查充值档位 → 选择档位 → 提交充值 → 跳转支付 膨胀金转充流程 ：查询膨胀金 → 签署协议 → 申请转充值 → 异步处理（冻结→预占→下单→解冻）

## 结构
#### 业务流程

**卡查看流程**：进入"我的卡包" → 查汇总 → 选择卡类型 → 查列表（分页）→ 点击卡 → 查详情

**充值流程**：查充值档位 → 选择档位 → 提交充值 → 跳转支付

**膨胀金转充流程**：查询膨胀金 → 签署协议 → 申请转充值 → 异步处理（冻结→预占→下单→解冻）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/my-cards.md#业务流程` |
