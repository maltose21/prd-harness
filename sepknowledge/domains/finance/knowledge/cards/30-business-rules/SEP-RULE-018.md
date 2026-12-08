---
schema_version: 1
id: SEP-RULE-018
type: business-rule
title: B-JF-01 增加申请人/审批人/审批日志及申请、续期、注销场景…
domain: finance
tags:
- B-JF-01
- jifen-soa
- business-rule
- 代码同步
- finance
summary: 增加申请人/审批人/审批日志及申请、续期、注销场景；状态为 VALID/CANCELLED/INVALID，补到期日、审批部门和 APPLY/APPROVAL。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jifen-soa.md#L179-L179
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-JF-01
  repo: jifen-soa
  commit:
  - 4e85b35e
  - 550d01bb
  - 3df0c8af
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 增加申请人/审批人/审批日志及申请、续期、注销场景；状态为 VALID/CANCELLED/INVALID，补到期日、审批部门和 APPLY/APPROVAL。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-JF-01
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jifen-soa/jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/EJoyskyPermissionType.java:5-15
- jifen-soa/jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/UserStatusEnums.java:13-23
gaps:
- 动作
---

# B-JF-01 增加申请人/审批人/审批日志及申请、续期、注销场景…

## 定义
增加申请人/审批人/审批日志及申请、续期、注销场景；状态为 VALID/CANCELLED/INVALID，补到期日、审批部门和 APPLY/APPROVAL。

## 结构
增加申请人/审批人/审批日志及申请、续期、注销场景；状态为 VALID/CANCELLED/INVALID，补到期日、审批部门和 APPLY/APPROVAL。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jifen-soa.md#L179-L179` |
