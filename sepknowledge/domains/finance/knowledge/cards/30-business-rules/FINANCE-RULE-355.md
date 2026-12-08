---
schema_version: 1
id: FINANCE-RULE-355
type: business-rule
title: error-codes · 1xxx 活动 / 商品 / 加密校验
domain: finance
tags:
- error-codes
- 1xxx 活动 / 商品 / 加密校验
- finance
- finance:error-codes.md#1xxx 活动 / 商品 / 加密校验
summary: 1xxx 活动 / 商品 / 加密校验
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#1xxx 活动 / 商品 / 加密校验
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#1xxx 活动 / 商品 / 加密校验
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 410
  legacy_end_line: 421
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 1xxx 活动 / 商品 / 加密校验
  conclusion: 1xxx 活动 / 商品 / 加密校验
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 1xxx 活动 / 商品 / 加密校验

## 定义
1xxx 活动 / 商品 / 加密校验

## 结构
##### 1xxx 活动 / 商品 / 加密校验

| code | 内部信息 | 用户提示 |
|------|---------|---------|
| 1000 | SUCCESS | SUCCESS |
| 1001 | 活动商品不存在 | 活动商品不存在 |
| 1002 | 活动不存在 | 活动不存在 |
| 1028 | 会员生日兑换限制不通过 | 会员生日兑换限制不通过 |
| 1062 | 很抱歉，当前参与人数太多，去看看其他服务吧，总有一款适合你！ | 同左 |
| 1068 | 活动已结束或不存在，看下其他活动吧~~ | 同左 |
| 1070 | 兑换太快，请稍后重试（加密数据校验失败） | 兑换太快，请稍后重试 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#1xxx 活动 / 商品 / 加密校验` |
