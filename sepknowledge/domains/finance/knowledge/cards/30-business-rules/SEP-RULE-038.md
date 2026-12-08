---
schema_version: 1
id: SEP-RULE-038
type: business-rule
title: B-NS-03 新增申请人和审批人状态扫描：在职未到期 VALID…
domain: finance
tags:
- B-NS-03
- newsoa.jpos
- business-rule
- 代码同步
- finance
summary: 新增申请人和审批人状态扫描：在职未到期 VALID、到期 CANCELLED、离职或不存在 INVALID，审批人失效解除申请人关联；trigger ref 当前注释，另有 token 手动入口。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L141-L141
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NS-03
  repo: newsoa.jpos
  commit:
  - aa9cf179
  - c1ad954f
  - e1a13c07
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 新增申请人和审批人状态扫描：在职未到期 VALID、到期 CANCELLED、离职或不存在 INVALID，审批人失效解除申请人关联；trigger ref 当前注释，另有 token 手动入口。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NS-03
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/impl/UserStatusTaskServiceImpl.java:22-28
- newsoa.jpos/jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/convert/UserStatusConverter.java:26-40
- newsoa.jpos/jpos-soa-job/src/main/java/com/jd/jpos/job/action/TestController.java:628-635
gaps:
- 动作
---

# B-NS-03 新增申请人和审批人状态扫描：在职未到期 VALID…

## 定义
新增申请人和审批人状态扫描：在职未到期 VALID、到期 CANCELLED、离职或不存在 INVALID，审批人失效解除申请人关联；trigger ref 当前注释，另有 token 手动入口。

## 结构
新增申请人和审批人状态扫描：在职未到期 VALID、到期 CANCELLED、离职或不存在 INVALID，审批人失效解除申请人关联；trigger ref 当前注释，另有 token 手动入口。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L141-L141` |
