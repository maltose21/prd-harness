---
schema_version: 1
id: SEP-RULE-037
type: business-rule
title: B-NS-02 申请、续期、注销回调按审批状态更新人员有效期、状态…
domain: finance
tags:
- B-NS-02
- newsoa.jpos
- business-rule
- 代码同步
- finance
summary: 申请、续期、注销回调按审批状态更新人员有效期、状态、审批部门和关联关系；仅审批通过执行权限落库，失败或重复消息不重复推进。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L140-L140
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NS-02
  repo: newsoa.jpos
  commit:
  - 50a2538f
  - e2920ef1
  - fcc1de3c
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 申请、续期、注销回调按审批状态更新人员有效期、状态、审批部门和关联关系；仅审批通过执行权限落库，失败或重复消息不重复推进。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NS-02
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityApplicantAuditStatusUpdateImpl.java:74
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityRiskApprovalAuditStatusUpdateImpl.java:81
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/PermissionCancelApprovalInstanceUpdateImpl.java:80
gaps:
- 动作
---

# B-NS-02 申请、续期、注销回调按审批状态更新人员有效期、状态…

## 定义
申请、续期、注销回调按审批状态更新人员有效期、状态、审批部门和关联关系；仅审批通过执行权限落库，失败或重复消息不重复推进。

## 结构
申请、续期、注销回调按审批状态更新人员有效期、状态、审批部门和关联关系；仅审批通过执行权限落库，失败或重复消息不重复推进。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L140-L140` |
