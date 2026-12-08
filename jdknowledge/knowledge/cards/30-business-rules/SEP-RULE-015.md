---
schema_version: 1
id: SEP-RULE-015
type: business-rule
title: 老限制开关仍存在，兼容需求不能只看新链路
domain: sep
tags:
- 老限制开关仍存在
- 兼容需求不能只看新链路
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 老限制开关仍存在，兼容需求不能只看新链路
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
  legacy_id: jd-sep-R002
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRuleOld
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 老限制开关仍存在，兼容需求不能只看新链路
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 老限制开关仍存在，兼容需求不能只看新链路

## 定义
老限制开关仍存在，兼容需求不能只看新链路

## 结构
- [jd-sep-R002] `ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRuleOld`：老限制开关仍存在，兼容需求不能只看新链路(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#业务规则要点` |
