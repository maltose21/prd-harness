---
schema_version: 1
id: FINANCE-RULE-033
type: business-rule
title: 回滚与扣除分离
domain: finance
tags:
- 回滚与扣除分离
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
- 消费回滚
- 收入回滚
- 消费
summary: 回滚与扣除分离处理，逆向需求必须说明原交易、用户和回滚原因，避免无原单冲正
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
  legacy_id: jifen-soa-R003
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 9
  legacy_end_line: 9
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanRpcManagerServiceImpl.rollbackeBeans
  source: code
  repo: jifen-soa
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 回滚与扣除分离处理，逆向需求必须说明原交易、用户和回滚原因，避免无原单冲正
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 回滚与扣除分离

## 定义
回滚与扣除分离处理，逆向需求必须说明原交易、用户和回滚原因，避免无原单冲正

## 结构
- [jifen-soa-R003] `JingBeanRpcManagerServiceImpl.rollbackeBeans`：回滚与扣除分离处理，逆向需求必须说明原交易、用户和回滚原因，避免无原单冲正(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#业务规则要点` |
