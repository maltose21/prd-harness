---
schema_version: 1
id: FINANCE-RULE-141
type: business-rule
title: A/B主路径分页查询以charge back status !=…
domain: finance
tags:
- A/B主路径分页查询以charge_back_status != 2过滤未全退批次
- TRD要求排序落在SQL层而非Java页内排序
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: A/B主路径分页查询以 charge back status != 2 过滤未全退批次，TRD要求排序落在SQL层而非Java页内排序
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R010
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanDetailByPage
  source: TRD-批次3
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次3-marketingbeans
  conclusion: A/B主路径分页查询以 charge back status != 2 过滤未全退批次，TRD要求排序落在SQL层而非Java页内排序
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# A/B主路径分页查询以charge back status !=…

## 定义
A/B主路径分页查询以 charge back status != 2 过滤未全退批次，TRD要求排序落在SQL层而非Java页内排序

## 结构
- [marketingbeans-R010] `MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanDetailByPage`：A/B主路径分页查询以`charge_back_status != 2`过滤未全退批次，TRD要求排序落在SQL层而非Java页内排序(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanDetailByPage,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans` |
