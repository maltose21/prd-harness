---
schema_version: 1
id: FINANCE-RULE-164
type: business-rule
title: 退款退豆按原批次原有效期继承，已过期不退；降级兜底发180天；旧9…
domain: finance
tags:
- 退款退豆按原批次原有效期继承
- 已过期不退；降级兜底发180天；旧90天口径已废
- 回滚
- 冲正
- 逆向
- 退京豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: （113/327行）：退款退豆按原营销豆批次原有效期继承（ buildOldRefundMarketingBeanDetail 的 setEndTime(oldBeanDetail.getEndTime()) ），已过期不退；降级兜底（开关/找不到原流水）发
  180 天。旧"重算 90 天"口径已废，代码无 90 天…
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#豆种有效期代码真相-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R029
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 54
  legacy_end_line: 54
  last_verified_basis: legacy_last_verified
  code_anchor: SingleRefundTaskNewServiceImpl
  source: code
  repo: marketingbeans
  rule_type: rule
  trigger: 豆种有效期代码真相-marketingbeans
  conclusion: （113/327行）：退款退豆按原营销豆批次原有效期继承（ buildOldRefundMarketingBeanDetail 的 setEndTime(oldBeanDetail.getEndTime()) ），已过期不退；降级兜底（开关/找不到原流水）发
    180 天。旧"重算 90 天"口径已废，代码无 90 天…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退款退豆按原批次原有效期继承，已过期不退；降级兜底发180天；旧9…

## 定义
（113/327行）：退款退豆按原营销豆批次原有效期继承（ buildOldRefundMarketingBeanDetail 的 setEndTime(oldBeanDetail.getEndTime()) ），已过期不退；降级兜底（开关/找不到原流水）发 180 天。旧"重算 90 天"口径已废，代码无 90 天…

## 结构
- [marketingbeans-R029] `SingleRefundTaskNewServiceImpl`（113/327行）：退款退豆按原营销豆批次原有效期继承（`buildOldRefundMarketingBeanDetail` 的 `setEndTime(oldBeanDetail.getEndTime())`），已过期不退；降级兜底（开关/找不到原流水）发 180 天。旧"重算 90 天"口径已废，代码无 90 天逻辑(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#豆种有效期代码真相-marketingbeans` |
