---
schema_version: 1
id: FINANCE-RULE-183
type: business-rule
title: P-3178 PLUS异业商品模式为手机号-手机号必须传入手机号
domain: finance
tags:
- P-3178
- '3178'
- 异业商品模式为手机号
- 手机号必须传入手机号同左
- 新增
- finance
- finance-EC-P-3178-L172
summary: PLUS异业商品模式为手机号-手机号必须传入手机号｜用户提示：同左（2026-07 新增）
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-3xxx 活动 / 库存 / 积分 / 权益 / NFT / 取消
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-P-3178-L172
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 172
  legacy_end_line: 172
  last_verified_basis: legacy_last_verified
  arch: fin-point-mall
  rule_type: error_code
  trigger: P-3xxx 活动 / 库存 / 积分 / 权益 / NFT / 取消
  conclusion: PLUS异业商品模式为手机号-手机号必须传入手机号｜用户提示：同左（2026-07 新增）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P-3178 PLUS异业商品模式为手机号-手机号必须传入手机号

## 定义
PLUS异业商品模式为手机号-手机号必须传入手机号｜用户提示：同左（2026-07 新增）

## 结构
| P-3178 | PLUS异业商品模式为手机号-手机号必须传入手机号 | 同左（2026-07 新增）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-3xxx 活动 / 库存 / 积分 / 权益 / NFT / 取消` |
