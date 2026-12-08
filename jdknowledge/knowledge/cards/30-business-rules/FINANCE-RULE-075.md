---
schema_version: 1
id: FINANCE-RULE-075
type: business-rule
title: 交易回滚有重复判断，逆向消息需要幂等
domain: finance
tags:
- 交易回滚有重复判断
- 逆向消息需要幂等
- finance
- JingbeanTradeRollbackMqMessageListener.rollbackNotRepeat
- jingbean-binlake-R005
summary: 交易回滚有重复判断，逆向消息需要幂等
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-binlake-R005
  legacy_type: rule
  legacy_path: applications/jingbean-binlake/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: JingbeanTradeRollbackMqMessageListener.rollbackNotRepeat
  source: code
  repo: jingbean-binlake
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 交易回滚有重复判断，逆向消息需要幂等
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 交易回滚有重复判断，逆向消息需要幂等

## 定义
交易回滚有重复判断，逆向消息需要幂等

## 结构
- [jingbean-binlake-R005] `JingbeanTradeRollbackMqMessageListener.rollbackNotRepeat`：交易回滚有重复判断，逆向消息需要幂等(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/business-rules.md#业务规则要点` |
