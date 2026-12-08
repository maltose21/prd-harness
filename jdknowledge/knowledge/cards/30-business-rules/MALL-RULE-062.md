---
schema_version: 1
id: MALL-RULE-062
type: business-rule
title: point-shop-sep-score · common-ris…
domain: mall
tags:
- common-risks
- 易错点
- mall
- point-shop-sep-score:common-risks#易错点
summary: 易错点 - ScoreRollBackConsumeOperateHandler.checkScoreChangeRepeat ：幂等校验漏掉会重复回滚积分。 - ScoreRollBackConsumeOperateHandler.checkScoreRule
  ：风控规则不通过不能继续回滚。 - IncomeIde…
confidence: tentative
source_refs:
- applications/point-shop-sep-score/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep-score:common-risks#易错点
  legacy_type: section
  legacy_path: applications/point-shop-sep-score/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep-score
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - ScoreRollBackConsumeOperateHandler.checkScoreChangeRepeat ：幂等校验漏掉会重复回滚积分。 - ScoreRollBackConsumeOperateHandler.checkScoreRule
    ：风控规则不通过不能继续回滚。 - IncomeIde…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep-score · common-ris…

## 定义
易错点 - ScoreRollBackConsumeOperateHandler.checkScoreChangeRepeat ：幂等校验漏掉会重复回滚积分。 - ScoreRollBackConsumeOperateHandler.checkScoreRule ：风控规则不通过不能继续回滚。 - IncomeIde…

## 结构
#### 易错点

- `ScoreRollBackConsumeOperateHandler.checkScoreChangeRepeat`：幂等校验漏掉会重复回滚积分。
- `ScoreRollBackConsumeOperateHandler.checkScoreRule`：风控规则不通过不能继续回滚。
- `IncomeIdempotCheckServiceImpl.check`：收入发放缺幂等键会重复发积分。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep-score/system_facts/common-risks.md#易错点` |
