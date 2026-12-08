---
schema_version: 1
id: FINANCE-RULE-099
type: business-rule
title: TCC一阶段必须携带txId/actionId并先检查EMPTY…
domain: finance
tags:
- TCC一阶段必须携带txId/actionId并先检查EMPTY_ROLLBACK_FLAG
- 命中空回滚标记时返回“分布式事务存在悬挂问题”
- 防止rollback先到后prepare继续扣豆
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: TCC一阶段必须携带 txId / actionId 并先检查 EMPTY ROLLBACK FLAG ，命中空回滚标记时返回“分布式事务存在悬挂问题”，防止rollback先到后prepare继续扣豆
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R007
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 20
  legacy_end_line: 20
  last_verified_basis: legacy_last_verified
  code_anchor: AbstractTransactionService.doPrepare
  source: TRD-批次3
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次3-jingbean-core
  conclusion: TCC一阶段必须携带 txId / actionId 并先检查 EMPTY ROLLBACK FLAG ，命中空回滚标记时返回“分布式事务存在悬挂问题”，防止rollback先到后prepare继续扣豆
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# TCC一阶段必须携带txId/actionId并先检查EMPTY…

## 定义
TCC一阶段必须携带 txId / actionId 并先检查 EMPTY ROLLBACK FLAG ，命中空回滚标记时返回“分布式事务存在悬挂问题”，防止rollback先到后prepare继续扣豆

## 结构
- [jingbean-core-R007] `AbstractTransactionService.doPrepare`：TCC一阶段必须携带`txId`/`actionId`并先检查`EMPTY_ROLLBACK_FLAG`，命中空回滚标记时返回“分布式事务存在悬挂问题”，防止rollback先到后prepare继续扣豆(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证AbstractTransactionService.doPrepare,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core` |
