---
schema_version: 1
id: FINANCE-RULE-049
type: business-rule
title: 跨境流水查询保留分页
domain: finance
tags:
- 跨境流水查询保留分页
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: KSA等跨境流水查询需要走对外明细接口并保留分页信息，不能直接要求下游读取内部表
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#TRD-批次5-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa-R016
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 33
  legacy_end_line: 33
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanCommonRpcServiceImpl.detailBeans
  source: TRD-批次5
  repo: jifen-soa
  rule_type: rule
  trigger: TRD-批次5-jifen-soa
  conclusion: KSA等跨境流水查询需要走对外明细接口并保留分页信息，不能直接要求下游读取内部表
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 跨境流水查询保留分页

## 定义
KSA等跨境流水查询需要走对外明细接口并保留分页信息，不能直接要求下游读取内部表

## 结构
- [jifen-soa-R016] `JingBeanCommonRpcServiceImpl.detailBeans`:KSA等跨境流水查询需要走对外明细接口并保留分页信息，不能直接要求下游读取内部表(来源:TRD-其他-KSA,代码已验证JingBeanCommonRpcServiceImpl.detailBeans,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#TRD-批次5-jifen-soa` |
