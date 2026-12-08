---
schema_version: 1
id: FINANCE-RULE-173
type: business-rule
title: marketingbeans · common-risks · 易…
domain: finance
tags:
- common-risks
- 易错点
- finance
- marketingbeans:common-risks#易错点
summary: 易错点 - SingleMarketingConsumeRollbackNewServiceImpl.doMarketingRollbackConsumeTaskHandle ：异步回滚涉及任务状态和余额缓存，重复执行必须按任务幂等处理。
  - SingleMarketingConsumeRollbackNewServ…
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:common-risks#易错点
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: marketingbeans
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - SingleMarketingConsumeRollbackNewServiceImpl.doMarketingRollbackConsumeTaskHandle ：异步回滚涉及任务状态和余额缓存，重复执行必须按任务幂等处理。
    - SingleMarketingConsumeRollbackNewServ…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · common-risks · 易…

## 定义
易错点 - SingleMarketingConsumeRollbackNewServiceImpl.doMarketingRollbackConsumeTaskHandle ：异步回滚涉及任务状态和余额缓存，重复执行必须按任务幂等处理。 - SingleMarketingConsumeRollbackNewServ…

## 结构
#### 易错点

- `SingleMarketingConsumeRollbackNewServiceImpl.doMarketingRollbackConsumeTaskHandle`：异步回滚涉及任务状态和余额缓存，重复执行必须按任务幂等处理。
- `SingleMarketingConsumeRollbackNewServiceImpl.buildExpiredTransactionDetail`：过期豆回滚不能恢复为可用豆，需按过期明细处理。
- `ExpireNoticeTaskServiceImpl.executeTask`：短信提醒阈值写死在任务逻辑附近，PRD 改提醒口径需同步任务配置。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/common-risks.md#易错点` |
