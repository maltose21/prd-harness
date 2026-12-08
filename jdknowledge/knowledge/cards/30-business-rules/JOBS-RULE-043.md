---
schema_version: 1
id: JOBS-RULE-043
type: business-rule
title: jingbean.dataBack.worker · busine…
domain: jobs
tags:
- business-rules
- 业务规则要点
- jobs
- jingbean.dataBack.worker:business-rules#业务规则要点
summary: 业务规则要点 - [jingbean.dataBack.worker-R001] TaskBaseService.findFailedOrderTask ：失败订单任务可被查询后重试，补偿需求应先定位失败任务(last verified:2026-11-02)。
  - [jingbean.dataBack.worker…
confidence: tentative
source_refs:
- applications/jingbean.dataBack.worker/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean.dataBack.worker:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jingbean.dataBack.worker/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean.dataBack.worker
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jingbean.dataBack.worker-R001] TaskBaseService.findFailedOrderTask ：失败订单任务可被查询后重试，补偿需求应先定位失败任务(last
    verified:2026-11-02)。 - [jingbean.dataBack.worker…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean.dataBack.worker · busine…

## 定义
业务规则要点 - [jingbean.dataBack.worker-R001] TaskBaseService.findFailedOrderTask ：失败订单任务可被查询后重试，补偿需求应先定位失败任务(last verified:2026-11-02)。 - [jingbean.dataBack.worker…

## 结构
#### 业务规则要点

- [jingbean.dataBack.worker-R001] `TaskBaseService.findFailedOrderTask`：失败订单任务可被查询后重试，补偿需求应先定位失败任务(last_verified:2026-11-02)。
- [jingbean.dataBack.worker-R002] `TaskBaseService.updateFailedTask`：长时间锁定任务可解锁，任务卡死需走解锁流程(last_verified:2026-11-02)。
- [jingbean.dataBack.worker-R003] `TaskBaseService.updateStatusSubTaskByCondition`：子任务状态可按条件批量更新，修复需求要限定范围(last_verified:2026-11-02)。
- [jingbean.dataBack.worker-R004] `DetailService.resetSyncFailureTask`：同步失败任务可重置为初始化，重跑要保留失败原因(last_verified:2026-11-02)。
- [jingbean.dataBack.worker-R005] `DetailService.updateSyncSucc`：执行成功后更新成功状态，避免重复处理(last_verified:2026-11-02)。
- [jingbean.dataBack.worker-R006] `DetailService.updateSyncLock`：执行前先锁定，批量任务要考虑并发锁(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean.dataBack.worker/system_facts/business-rules.md#业务规则要点` |
