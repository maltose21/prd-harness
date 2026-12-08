---
schema_version: 1
id: MALL-RULE-055
type: business-rule
title: 积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚
domain: mall
tags:
- 积分消费回滚有服务入口
- 逆向需求必须区分消费回滚和收入回滚
- mall
- SepScoreServiceImpl.rollBackConsumeScore
- point-shop-sep-score-R001
summary: 积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚
confidence: tentative
source_refs:
- applications/point-shop-sep-score/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep-score-R001
  legacy_type: rule
  legacy_path: applications/point-shop-sep-score/system_facts/business-rules.md
  legacy_line: 7
  legacy_end_line: 7
  last_verified_basis: legacy_last_verified
  code_anchor: SepScoreServiceImpl.rollBackConsumeScore
  source: code
  repo: point-shop-sep-score
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚

## 定义
积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚

## 结构
- [point-shop-sep-score-R001] `SepScoreServiceImpl.rollBackConsumeScore`：积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep-score/system_facts/business-rules.md#业务规则要点` |
