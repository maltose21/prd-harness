---
schema_version: 1
id: FINANCE-RULE-113
type: business-rule
title: TRD-2026-H1-9喜豆接口清单保留JingBeanJsfF…
domain: finance
tags:
- TRD-2026-H1-9喜豆接口清单保留JingBeanJsfFacade、XiBeanJsf
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: TRD-2026-H1-9喜豆接口清单保留 JingBeanJsfFacade 、 XiBeanJsfFacade 、 ActivityRuleJsfFacade 、 JingBeanReverseJsfFacade 、 JingBeanPoolJsfFacade
  等jpos-jx双机房别名；喜豆下线需求要逐接口确认…
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次6-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R019
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 38
  legacy_end_line: 38
  last_verified_basis: legacy_last_verified
  code_anchor: '[无代码锚点,业务规则]'
  source: TRD-批次6
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次6-jingbean-core
  conclusion: TRD-2026-H1-9喜豆接口清单保留 JingBeanJsfFacade 、 XiBeanJsfFacade 、 ActivityRuleJsfFacade 、 JingBeanReverseJsfFacade
    、 JingBeanPoolJsfFacade 等jpos-jx双机房别名；喜豆下线需求要逐接口确认…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# TRD-2026-H1-9喜豆接口清单保留JingBeanJsfF…

## 定义
TRD-2026-H1-9喜豆接口清单保留 JingBeanJsfFacade 、 XiBeanJsfFacade 、 ActivityRuleJsfFacade 、 JingBeanReverseJsfFacade 、 JingBeanPoolJsfFacade 等jpos-jx双机房别名；喜豆下线需求要逐接口确认…

## 结构
- [jingbean-core-R019] TRD-2026-H1-9喜豆接口清单保留`JingBeanJsfFacade`、`XiBeanJsfFacade`、`ActivityRuleJsfFacade`、`JingBeanReverseJsfFacade`、`JingBeanPoolJsfFacade`等jpos-jx双机房别名；喜豆下线需求要逐接口确认调用方切京豆，不能只下线单个worker(来源:TRD-2026-H1-9-喜豆接口清单,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次6-jingbean-core` |
