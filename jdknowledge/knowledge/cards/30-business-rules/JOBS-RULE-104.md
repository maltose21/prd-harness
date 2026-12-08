---
schema_version: 1
id: JOBS-RULE-104
type: business-rule
title: points-expire · business-rules ·…
domain: jobs
tags:
- business-rules
- 业务规则要点
- jobs
- points-expire:business-rules#业务规则要点
summary: 业务规则要点 - [points-expire-R001] UserExpireBeansDeductHandler.buildBalanceRequest ：扣过期豆前先构造普通豆余额查询请求，不能脱离余额校验(last verified:2026-11-02)。
  - [points-expire-R002] Us…
confidence: tentative
source_refs:
- applications/points-expire/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: points-expire:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: points-expire
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [points-expire-R001] UserExpireBeansDeductHandler.buildBalanceRequest ：扣过期豆前先构造普通豆余额查询请求，不能脱离余额校验(last
    verified:2026-11-02)。 - [points-expire-R002] Us…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# points-expire · business-rules ·…

## 定义
业务规则要点 - [points-expire-R001] UserExpireBeansDeductHandler.buildBalanceRequest ：扣过期豆前先构造普通豆余额查询请求，不能脱离余额校验(last verified:2026-11-02)。 - [points-expire-R002] Us…

## 结构
#### 业务规则要点

- [points-expire-R001] `UserExpireBeansDeductHandler.buildBalanceRequest`：扣过期豆前先构造普通豆余额查询请求，不能脱离余额校验(last_verified:2026-11-02)。
- [points-expire-R002] `UserExpireBeansDeductHandler.buildConsumeRequest`：过期扣减会构造普通豆消费请求，过期本质是账本扣减(last_verified:2026-11-02)。
- [points-expire-R003] `UserExpireBeansDeductHandler.updateUserYearBalance`：扣减后更新用户年度过期信息表(last_verified:2026-11-02)。
- [points-expire-R004] `UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansTask`：过期扣减通过线程池批量执行，PRD 需写批量与并发口径(last_verified:2026-11-02)。
- [points-expire-R005] `UserExpireBeansRetryDeductTaskServiceImpl.retryDeductUserExpireBeansTask`：失败过期扣减有重试任务，不能把首次失败当终态(last_verified:2026-11-02)。
- [points-expire-R006] `UserBalanceContrastTaskServiceImpl.contrastHandler`：存在余额数据比对任务，资损需求需写对账(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/business-rules.md#业务规则要点` |
