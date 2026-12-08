---
schema_version: 1
id: FINANCE-RULE-456
type: business-rule
title: 8023 抱歉，当前收货地址不支持销售或无货
domain: finance
tags:
- '8023'
- 抱歉
- 当前收货地址不支持销售或无货抱歉
- 当前收货地址不支持销售或无货
- finance
- finance-EC-8023-L541
summary: 抱歉，当前收货地址不支持销售或无货｜用户提示：抱歉，当前收货地址不支持销售或无货
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-8023-L541
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 541
  legacy_end_line: 541
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志
  conclusion: 抱歉，当前收货地址不支持销售或无货｜用户提示：抱歉，当前收货地址不支持销售或无货
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 8023 抱歉，当前收货地址不支持销售或无货

## 定义
抱歉，当前收货地址不支持销售或无货｜用户提示：抱歉，当前收货地址不支持销售或无货

## 结构
| 8023 | 抱歉，当前收货地址不支持销售或无货 | 同左 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志` |
