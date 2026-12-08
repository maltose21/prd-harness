---
schema_version: 1
id: SEP-RULE-006
type: business-rule
title: 伊藤消费豆迁移有独立监听，涉及伊藤必须单独自查
domain: sep
tags:
- 伊藤消费豆迁移有独立监听
- 涉及伊藤必须单独自查
- sep
- YiTengMoveConsumeBeansMessageListener.onMessage
- dispatchsvc-R005
summary: 伊藤消费豆迁移有独立监听，涉及伊藤必须单独自查
confidence: tentative
source_refs:
- applications/dispatchsvc/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: dispatchsvc-R005
  legacy_type: rule
  legacy_path: applications/dispatchsvc/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: YiTengMoveConsumeBeansMessageListener.onMessage
  source: code
  repo: dispatchsvc
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 伊藤消费豆迁移有独立监听，涉及伊藤必须单独自查
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 伊藤消费豆迁移有独立监听，涉及伊藤必须单独自查

## 定义
伊藤消费豆迁移有独立监听，涉及伊藤必须单独自查

## 结构
- [dispatchsvc-R005] `YiTengMoveConsumeBeansMessageListener.onMessage`：伊藤消费豆迁移有独立监听，涉及伊藤必须单独自查(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/dispatchsvc/system_facts/business-rules.md#业务规则要点` |
