---
schema_version: 1
id: FINANCE-RULE-100
type: business-rule
title: 回滚二阶段按pin路由后查询JingBeanPrepareVo，若…
domain: finance
tags:
- 回滚二阶段按pin路由后查询JingBeanPrepareVo
- 若查不到prepare记录则写入2小时空回滚标记并按重复结果返回
- 由调用方重试收敛最终状态
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 回滚二阶段按pin路由后查询 JingBeanPrepareVo ，若查不到prepare记录则写入2小时空回滚标记并按重复结果返回，由调用方重试收敛最终状态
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
  legacy_id: jingbean-core-R008
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: TransactionCommenBean.doRollback
  source: TRD-批次3
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次3-jingbean-core
  conclusion: 回滚二阶段按pin路由后查询 JingBeanPrepareVo ，若查不到prepare记录则写入2小时空回滚标记并按重复结果返回，由调用方重试收敛最终状态
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 回滚二阶段按pin路由后查询JingBeanPrepareVo，若…

## 定义
回滚二阶段按pin路由后查询 JingBeanPrepareVo ，若查不到prepare记录则写入2小时空回滚标记并按重复结果返回，由调用方重试收敛最终状态

## 结构
- [jingbean-core-R008] `TransactionCommenBean.doRollback`：回滚二阶段按pin路由后查询`JingBeanPrepareVo`，若查不到prepare记录则写入2小时空回滚标记并按重复结果返回，由调用方重试收敛最终状态(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证TransactionCommenBean.doRollback,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次3-jingbean-core` |
