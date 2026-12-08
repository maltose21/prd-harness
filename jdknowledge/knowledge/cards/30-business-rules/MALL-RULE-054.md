---
schema_version: 1
id: MALL-RULE-054
type: business-rule
title: point-shop-sep-score · business-r…
domain: mall
tags:
- business-rules
- 业务规则要点
- mall
- point-shop-sep-score:business-rules#业务规则要点
summary: 业务规则要点 - [point-shop-sep-score-R001] SepScoreServiceImpl.rollBackConsumeScore ：积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚(last
  verified:2026-11-02)。 - [point-shop-sep-score…
confidence: tentative
source_refs:
- applications/point-shop-sep-score/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep-score:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/point-shop-sep-score/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep-score
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [point-shop-sep-score-R001] SepScoreServiceImpl.rollBackConsumeScore ：积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚(last
    verified:2026-11-02)。 - [point-shop-sep-score…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep-score · business-r…

## 定义
业务规则要点 - [point-shop-sep-score-R001] SepScoreServiceImpl.rollBackConsumeScore ：积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚(last verified:2026-11-02)。 - [point-shop-sep-score…

## 结构
#### 业务规则要点

- [point-shop-sep-score-R001] `SepScoreServiceImpl.rollBackConsumeScore`：积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚(last_verified:2026-11-02)。
- [point-shop-sep-score-R002] `SepScoreOutServiceImpl.rollBackConsumeScoreByPlanName`：按计划名回滚扣减积分，计划名是关键维度(last_verified:2026-11-02)。
- [point-shop-sep-score-R003] `ScoreRollBackConsumeOperateHandler.checkScoreRule`：消费回滚会校验积分渠道风控规则(last_verified:2026-11-02)。
- [point-shop-sep-score-R004] `ScoreRollBackConsumeOperateHandler.checkScoreChangeRepeat`：回滚前校验积分操作是否重复，幂等是核心规则(last_verified:2026-11-02)。
- [point-shop-sep-score-R005] `ScoreRollBackConsumeOperateHandler.buildScoreOperateParam`：回滚会构建积分操作入参，业务类型决定后续处理(last_verified:2026-11-02)。
- [point-shop-sep-score-R006] `IncomeIdempotCheckServiceImpl.check`：积分收入也有幂等检查，发放类需求必须给幂等键(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep-score/system_facts/business-rules.md#业务规则要点` |
