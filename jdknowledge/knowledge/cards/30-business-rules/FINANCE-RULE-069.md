---
schema_version: 1
id: FINANCE-RULE-069
type: business-rule
title: 新增用豆/返豆屏蔽审批日志 RPC DTO：携带流程实例、操作人、…
domain: finance
tags:
- 新增用豆/返豆屏蔽审批日志 RPC DTO：携带流程实例、操作人、审批状态、表单 extJson、shieldType 与 APPLY/APPROVAL processType；shieldType 区分 SHIELD_BEAN_USE 与
  SHIELD_RETURN_BEAN。
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: 新增用豆/返豆屏蔽审批日志 RPC DTO：携带流程实例、操作人、审批状态、表单 extJson、shieldType 与 APPLY/APPROVAL processType；shieldType 区分 SHIELD BEAN
  USE 与 SHIELD RETURN BEAN。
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
  legacy_id: jifen-soa-R022
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 37
  legacy_end_line: 37
  last_verified_basis: legacy_last_verified
  code_anchor: ShieldApprovalLog
  source: code
  repo: jifen-soa
  rule_type: rule
  trigger: 代码同步2026-12-08-jifen-soa
  conclusion: 新增用豆/返豆屏蔽审批日志 RPC DTO：携带流程实例、操作人、审批状态、表单 extJson、shieldType 与 APPLY/APPROVAL processType；shieldType 区分 SHIELD
    BEAN USE 与 SHIELD RETURN BEAN。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 新增用豆/返豆屏蔽审批日志 RPC DTO：携带流程实例、操作人、…

## 定义
新增用豆/返豆屏蔽审批日志 RPC DTO：携带流程实例、操作人、审批状态、表单 extJson、shieldType 与 APPLY/APPROVAL processType；shieldType 区分 SHIELD BEAN USE 与 SHIELD RETURN BEAN。

## 结构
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
