---
schema_version: 1
id: FINANCE-RULE-388
type: business-rule
title: 3012 补偿兑换次数限制异常，请重试
domain: finance
tags:
- '3012'
- 补偿兑换次数限制异常
- 请重试同左
- 与
- 重复
- finance
- finance-EC-3012-L454
summary: 补偿兑换次数限制异常，请重试｜用户提示：同左 ⚠️ 与 STOCK NOT LOCK 3012 重复
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#3xxx 兑换核心流程 / 库存 / 积分 / 短信 / 藏品 / 取消
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-3012-L454
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 454
  legacy_end_line: 454
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 3xxx 兑换核心流程 / 库存 / 积分 / 短信 / 藏品 / 取消
  conclusion: 补偿兑换次数限制异常，请重试｜用户提示：同左 ⚠️ 与 STOCK NOT LOCK 3012 重复
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 3012 补偿兑换次数限制异常，请重试

## 定义
补偿兑换次数限制异常，请重试｜用户提示：同左 ⚠️ 与 STOCK NOT LOCK 3012 重复

## 结构
| 3012 | 补偿兑换次数限制异常，请重试 | 同左 ⚠️ 与 STOCK_NOT_LOCK 3012 重复 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#3xxx 兑换核心流程 / 库存 / 积分 / 短信 / 藏品 / 取消` |
