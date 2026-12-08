---
schema_version: 1
id: SEP-RULE-031
type: business-rule
title: B-NA-07 token 原子防重10分钟且异常拒绝；活动锁内在…
domain: finance
tags:
- B-NA-07
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: token 原子防重10分钟且异常拒绝；活动锁内在途互斥、余额和主记录短事务；批次号 JS-yyyyMMdd-五位日序列；明细锁外分批，明细/审批失败终止批次并逻辑删明细。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L134-L134
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-07
  repo: newadmin.jpos
  commit:
  - cdad098b
  - d9bf92998
  - dac9b8ae
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: token 原子防重10分钟且异常拒绝；活动锁内在途互斥、余额和主记录短事务；批次号 JS-yyyyMMdd-五位日序列；明细锁外分批，明细/审批失败终止批次并逻辑删明细。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-07
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:140-159
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:254-348
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueSubmitTokenHelper.java:55-78
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueApplyNoGenerator.java:45-70
gaps:
- 动作
---

# B-NA-07 token 原子防重10分钟且异常拒绝；活动锁内在…

## 定义
token 原子防重10分钟且异常拒绝；活动锁内在途互斥、余额和主记录短事务；批次号 JS-yyyyMMdd-五位日序列；明细锁外分批，明细/审批失败终止批次并逻辑删明细。

## 结构
token 原子防重10分钟且异常拒绝；活动锁内在途互斥、余额和主记录短事务；批次号 JS-yyyyMMdd-五位日序列；明细锁外分批，明细/审批失败终止批次并逻辑删明细。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L134-L134` |
