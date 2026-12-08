---
schema_version: 1
id: FINANCE-RULE-066
type: business-rule
title: jifen-soa · data-model · 代码同步2026…
domain: finance
tags:
- data-model
- 代码同步2026-12-08-jifen-soa
- finance
- jifen-soa:data-model#代码同步2026-12-08-jifen-soa
summary: '[代码同步2026-12-08-jifen-soa] - [jifen-soa-R020] EJoyskyPermissionType ：RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态
  VALID/CANCELLED/INVALID，流程类型 APPLY/A…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/data-model.md#代码同步2026-12-08-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:data-model#代码同步2026-12-08-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 33
  legacy_end_line: 37
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  rule_type: section
  trigger: 代码同步2026-12-08-jifen-soa
  conclusion: '[代码同步2026-12-08-jifen-soa] - [jifen-soa-R020] EJoyskyPermissionType ：RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态
    VALID/CANCELLED/INVALID，流程类型 APPLY/A…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · data-model · 代码同步2026…

## 定义
[代码同步2026-12-08-jifen-soa] - [jifen-soa-R020] EJoyskyPermissionType ：RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态 VALID/CANCELLED/INVALID，流程类型 APPLY/A…

## 结构
#### [代码同步2026-12-08-jifen-soa]

- [jifen-soa-R020] `EJoyskyPermissionType`：RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态 VALID/CANCELLED/INVALID，流程类型 APPLY/APPROVAL。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/EJoyskyPermissionType.java:5#EJoyskyPermissionType；jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/UserStatusEnums.java:13#UserStatusEnums；jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/ProcessTypeEnum.java:10#ProcessTypeEnum,last_verified:2026-12-08)。
- [jifen-soa-R021] `ActivityRule 延期字段`：豆池延期 RPC 契约扩展：ActivityRule 增加 activityId、applyEndDate、startDate/endDate，Activity 增加申请人 erpId，操作日志新增 POOL_EXTENSION=36。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ActivityRule.java:259#ActivityRule 延期字段；jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/LogOperateType.java:56#LogOperateType.POOL_EXTENSION,last_verified:2026-12-08)。
- [jifen-soa-R022] `ShieldApprovalLog`：新增用豆/返豆屏蔽审批日志 RPC DTO：携带流程实例、操作人、审批状态、表单 extJson、shieldType 与 APPLY/APPROVAL processType；shieldType 区分 SHIELD_BEAN_USE 与 SHIELD_RETURN_BEAN。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ShieldApprovalLog.java:40#ShieldApprovalLog,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/data-model.md#代码同步2026-12-08-jifen-soa` |
