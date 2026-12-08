---
schema_version: 1
id: FINANCE-RULE-067
type: business-rule
title: RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注…
domain: finance
tags:
- RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态 VALID/CANCELLED/INVALID
- 流程类型 APPLY/APPROVAL。
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态 VALID/CANCELLED/INVALID，流程类型 APPLY/APPROVAL。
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
  legacy_id: jifen-soa-R020
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 35
  legacy_end_line: 35
  last_verified_basis: legacy_last_verified
  code_anchor: EJoyskyPermissionType
  source: code
  repo: jifen-soa
  rule_type: rule
  trigger: 代码同步2026-12-08-jifen-soa
  conclusion: RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态 VALID/CANCELLED/INVALID，流程类型 APPLY/APPROVAL。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注…

## 定义
RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态 VALID/CANCELLED/INVALID，流程类型 APPLY/APPROVAL。

## 结构
- [jifen-soa-R020] `EJoyskyPermissionType`：RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态 VALID/CANCELLED/INVALID，流程类型 APPLY/APPROVAL。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/EJoyskyPermissionType.java:5#EJoyskyPermissionType；jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/UserStatusEnums.java:13#UserStatusEnums；jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/ProcessTypeEnum.java:10#ProcessTypeEnum,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/data-model.md#代码同步2026-12-08-jifen-soa` |
