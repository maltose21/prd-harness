---
schema_version: 1
id: FINANCE-RULE-131
type: business-rule
title: 回滚任务会记录营销活动退款/退货上下文，逆向需求必须保留原活动和原…
domain: finance
tags:
- 回滚任务会记录营销活动退款/退货上下文
- 逆向需求必须保留原活动和原交易信息
- 冲正
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
- 消费回滚
summary: 回滚任务会记录营销活动退款/退货上下文，逆向需求必须保留原活动和原交易信息
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R002
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: SingleMarketingConsumeRollbackNewServiceImpl.buildMarketingRollbackConsumeTaskVo
  source: code
  repo: marketingbeans
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 回滚任务会记录营销活动退款/退货上下文，逆向需求必须保留原活动和原交易信息
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 回滚任务会记录营销活动退款/退货上下文，逆向需求必须保留原活动和原…

## 定义
回滚任务会记录营销活动退款/退货上下文，逆向需求必须保留原活动和原交易信息

## 结构
- [marketingbeans-R002] `SingleMarketingConsumeRollbackNewServiceImpl.buildMarketingRollbackConsumeTaskVo`：回滚任务会记录营销活动退款/退货上下文，逆向需求必须保留原活动和原交易信息(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#业务规则要点` |
