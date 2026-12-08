---
schema_version: 1
id: FINANCE-RULE-101
type: business-rule
title: 同一事务只允许单一阶段推进，PREPARE可进入二阶段、相同阶段重…
domain: finance
tags:
- 同一事务只允许单一阶段推进
- PREPARE可进入二阶段、相同阶段重复返回REPEAT、阶段冲突返回系统异常并需人工排查
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 同一事务只允许单一阶段推进，PREPARE可进入二阶段、相同阶段重复返回REPEAT、阶段冲突返回系统异常并需人工排查
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R009
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: TransactionCommenBean.checkTxStage
  source: TRD-批次3
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次3-jingbean-core
  conclusion: 同一事务只允许单一阶段推进，PREPARE可进入二阶段、相同阶段重复返回REPEAT、阶段冲突返回系统异常并需人工排查
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 同一事务只允许单一阶段推进，PREPARE可进入二阶段、相同阶段重…

## 定义
同一事务只允许单一阶段推进，PREPARE可进入二阶段、相同阶段重复返回REPEAT、阶段冲突返回系统异常并需人工排查

## 结构
- [jingbean-core-R009] `TransactionCommenBean.checkTxStage`：同一事务只允许单一阶段推进，PREPARE可进入二阶段、相同阶段重复返回REPEAT、阶段冲突返回系统异常并需人工排查(来源:TRD-2026-H2-8-core回滚故障复盘,代码已验证TransactionCommenBean.checkTxStage,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core` |
