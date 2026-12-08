---
schema_version: 1
id: FINANCE-RULE-098
type: business-rule
title: jingbean-core · business-rules ·…（3）
domain: finance
tags:
- business-rules
- TRD-批次3-jingbean-core
- finance
- jingbean-core:business-rules#TRD-批次3-jingbean-core
summary: '[TRD-批次3-jingbean-core] - [jingbean-core-R007] AbstractTransactionService.doPrepare ：TCC一阶段必须携带 txId / actionId
  并先检查 EMPTY ROLLBACK FLAG ，命中空回滚标记时返回“分布式事务存在悬挂问…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core:business-rules#TRD-批次3-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 18
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: jingbean-core
  rule_type: section
  trigger: TRD-批次3-jingbean-core
  conclusion: '[TRD-批次3-jingbean-core] - [jingbean-core-R007] AbstractTransactionService.doPrepare ：TCC一阶段必须携带 txId / actionId
    并先检查 EMPTY ROLLBACK FLAG ，命中空回滚标记时返回“分布式事务存在悬挂问…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · business-rules ·…（3）

## 定义
[TRD-批次3-jingbean-core] - [jingbean-core-R007] AbstractTransactionService.doPrepare ：TCC一阶段必须携带 txId / actionId 并先检查 EMPTY ROLLBACK FLAG ，命中空回滚标记时返回“分布式事务存在悬挂问…

## 结构
#### [TRD-批次3-jingbean-core]

- [jingbean-core-R007] `AbstractTransactionService.doPrepare`：TCC一阶段必须携带`txId`/`actionId`并先检查`EMPTY_ROLLBACK_FLAG`，命中空回滚标记时返回“分布式事务存在悬挂问题”，防止rollback先到后prepare继续扣豆(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证AbstractTransactionService.doPrepare,last_verified:2026-09-06)。
- [jingbean-core-R008] `TransactionCommenBean.doRollback`：回滚二阶段按pin路由后查询`JingBeanPrepareVo`，若查不到prepare记录则写入2小时空回滚标记并按重复结果返回，由调用方重试收敛最终状态(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证TransactionCommenBean.doRollback,last_verified:2026-09-06)。
- [jingbean-core-R009] `TransactionCommenBean.checkTxStage`：同一事务只允许单一阶段推进，PREPARE可进入二阶段、相同阶段重复返回REPEAT、阶段冲突返回系统异常并需人工排查(来源:TRD-2026-H2-8-core回滚故障复盘,代码已验证TransactionCommenBean.checkTxStage,last_verified:2026-09-06)。
- [jingbean-core-R010] `JingBeanDeductionFacadeImpl.deductionRuleCalcAndSplit`：挽单/修改订单/抵扣修复类需求走抵扣计算并拆分结果时，必须保留SKU维度拆分和回滚验证，不得只按整单金额判断(来源:TRD-2025-Q4-抵扣问题修复,代码已验证JingBeanDeductionFacadeImpl.deductionRuleCalcAndSplit,last_verified:2026-09-06)。
- [jingbean-core-R011] `BeanDeductionRuleBaseService.deductionRuleCalcAndSplit`：指数国补与抵扣修复会依赖规则计算+拆分链路，PRD需明确站点、渠道、用户标识、金额单位和费用拆分口径(来源:TRD-2025-Q3-16-指数国补设计,代码已验证BeanDeductionRuleBaseService.deductionRuleCalcAndSplit,last_verified:2026-09-06)。
- [jingbean-core-R012] `RuleQueryApiImpl.queryRule`：抵扣/国补规则按站点和渠道查询，规则变更要说明缓存刷新、生效延迟和新旧规则兼容窗口(来源:TRD-2025-Q3-16-指数国补上线,代码已验证RuleQueryApiImpl.queryRule,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core` |
