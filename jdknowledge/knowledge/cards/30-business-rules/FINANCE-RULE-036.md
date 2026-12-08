---
schema_version: 1
id: FINANCE-RULE-036
type: business-rule
title: 抵扣规则存在pin维度明细
domain: finance
tags:
- 抵扣规则存在pin维度明细
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: 抵扣规则存在 pin 维度明细，PRD 涉及用户能否用豆时需考虑用户维度黑白名单/授权
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa-R006
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 12
  legacy_end_line: 12
  last_verified_basis: legacy_last_verified
  code_anchor: BeanDeductionRuleQueryApiImpl.queryUserPinRuleDetail
  source: code
  repo: jifen-soa
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 抵扣规则存在 pin 维度明细，PRD 涉及用户能否用豆时需考虑用户维度黑白名单/授权
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 抵扣规则存在pin维度明细

## 定义
抵扣规则存在 pin 维度明细，PRD 涉及用户能否用豆时需考虑用户维度黑白名单/授权

## 结构
- [jifen-soa-R006] `BeanDeductionRuleQueryApiImpl.queryUserPinRuleDetail`：抵扣规则存在 pin 维度明细，PRD 涉及用户能否用豆时需考虑用户维度黑白名单/授权(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#业务规则要点` |
