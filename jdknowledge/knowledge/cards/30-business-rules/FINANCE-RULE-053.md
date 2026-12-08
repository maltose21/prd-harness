---
schema_version: 1
id: FINANCE-RULE-053
type: business-rule
title: 退单成功判断用受理成功码（6666），与赠送成功码（0000）两套…
domain: finance
tags:
- 退单成功判断用受理成功码（6666）
- 与赠送成功码（0000）两套口径
- 回滚
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: 退单冲正接口的成功判断以"接收成功"码（6666 受理口径）为准，与发豆/扣豆通用的"赠送成功"码（0000）是两套口径，PRD 描述退单结果判断与调用方对接时不得混用
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#代码同步2026-11-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa-R019
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 39
  legacy_end_line: 39
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanJsfChargeBackFacadeImpl.reverseChargeback
  source: code
  repo: jifen-soa
  rule_type: rule
  trigger: 代码同步2026-11-jifen-soa
  conclusion: 退单冲正接口的成功判断以"接收成功"码（6666 受理口径）为准，与发豆/扣豆通用的"赠送成功"码（0000）是两套口径，PRD 描述退单结果判断与调用方对接时不得混用
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退单成功判断用受理成功码（6666），与赠送成功码（0000）两套…

## 定义
退单冲正接口的成功判断以"接收成功"码（6666 受理口径）为准，与发豆/扣豆通用的"赠送成功"码（0000）是两套口径，PRD 描述退单结果判断与调用方对接时不得混用

## 结构
- [jifen-soa-R019] `JingBeanJsfChargeBackFacadeImpl.reverseChargeback`：退单冲正接口的成功判断以"接收成功"码（6666 受理口径）为准，与发豆/扣豆通用的"赠送成功"码（0000）是两套口径，PRD 描述退单结果判断与调用方对接时不得混用(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#代码同步2026-11-jifen-soa` |
