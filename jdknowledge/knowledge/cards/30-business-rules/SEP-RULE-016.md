---
schema_version: 1
id: SEP-RULE-016
type: business-rule
title: 商家侧取消兑换是独立能力，需写取消条件和后续积分/库存处理
domain: sep
tags:
- 商家侧取消兑换是独立能力
- 需写取消条件和后续积分/库存处理
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 商家侧取消兑换是独立能力，需写取消条件和后续积分/库存处理
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R003
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 9
  legacy_end_line: 9
  last_verified_basis: legacy_last_verified
  code_anchor: SepShopExchangeServiceImpl.cancelExchange
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 商家侧取消兑换是独立能力，需写取消条件和后续积分/库存处理
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 商家侧取消兑换是独立能力，需写取消条件和后续积分/库存处理

## 定义
商家侧取消兑换是独立能力，需写取消条件和后续积分/库存处理

## 结构
- [jd-sep-R003] `SepShopExchangeServiceImpl.cancelExchange`：商家侧取消兑换是独立能力，需写取消条件和后续积分/库存处理(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#业务规则要点` |
