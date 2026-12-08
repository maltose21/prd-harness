---
schema_version: 1
id: SEP-RULE-031
type: business-rule
title: 老积分商城资产回滚存在第三方积分回滚入口，取消/退积分需求需说明回…
domain: sep
tags:
- 老积分商城资产回滚存在第三方积分回滚入口
- 取消/退积分需求需说明回滚失败处理
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 老积分商城资产回滚存在第三方积分回滚入口，取消/退积分需求需说明回滚失败处理
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R016
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: DataWalletServiceImpl.rollBackScore
  source: TRD-批次1
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次1-jd-sep
  conclusion: 老积分商城资产回滚存在第三方积分回滚入口，取消/退积分需求需说明回滚失败处理
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 老积分商城资产回滚存在第三方积分回滚入口，取消/退积分需求需说明回…

## 定义
老积分商城资产回滚存在第三方积分回滚入口，取消/退积分需求需说明回滚失败处理

## 结构
- [jd-sep-R016] `DataWalletServiceImpl.rollBackScore`:老积分商城资产回滚存在第三方积分回滚入口，取消/退积分需求需说明回滚失败处理(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证DataWalletServiceImpl.rollBackScore,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep` |
