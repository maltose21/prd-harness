---
schema_version: 1
id: SEP-RULE-041
type: business-rule
title: B-NS-06 按流程实例主库查询，通过转待执行、驳回/取消转终止…
domain: finance
tags:
- B-NS-06
- newsoa.jpos
- business-rule
- 代码同步
- finance
summary: 按流程实例主库查询，通过转待执行、驳回/取消转终止；仅审批中可更新，audit_status=0 CAS 防重；随后还更新活动主表审批状态。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L152-L152
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NS-06
  repo: newsoa.jpos
  commit:
  - 4103f027
  - 84c89949
  - 91f380cc
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 按流程实例主库查询，通过转待执行、驳回/取消转终止；仅审批中可更新，audit_status=0 CAS 防重；随后还更新活动主表审批状态。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NS-06
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:56-109
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:129-156
gaps:
- 动作
---

# B-NS-06 按流程实例主库查询，通过转待执行、驳回/取消转终止…

## 定义
按流程实例主库查询，通过转待执行、驳回/取消转终止；仅审批中可更新，audit_status=0 CAS 防重；随后还更新活动主表审批状态。

## 结构
按流程实例主库查询，通过转待执行、驳回/取消转终止；仅审批中可更新，audit_status=0 CAS 防重；随后还更新活动主表审批状态。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L152-L152` |
