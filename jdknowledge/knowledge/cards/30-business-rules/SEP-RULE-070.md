---
schema_version: 1
id: SEP-RULE-070
type: business-rule
title: jd-sep · data-model · TRD-批次1-jd-…
domain: sep
tags:
- data-model
- TRD-批次1-jd-sep
- sep
- jd-sep:data-model#TRD-批次1-jd-sep
summary: '[TRD-批次1-jd-sep] - se activity ware.promo cost detail :活动商品促销成本分摊记录，批量提报落库并同步缓存（来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityWareMapper）。
  - se activity ware.jingbean c…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/data-model.md#TRD-批次1-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep:data-model#TRD-批次1-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/data-model.md
  legacy_line: 16
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: jd-sep
  rule_type: section
  trigger: TRD-批次1-jd-sep
  conclusion: '[TRD-批次1-jd-sep] - se activity ware.promo cost detail :活动商品促销成本分摊记录，批量提报落库并同步缓存（来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityWareMapper）。
    - se activity ware.jingbean c…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · data-model · TRD-批次1-jd-…

## 定义
[TRD-批次1-jd-sep] - se activity ware.promo cost detail :活动商品促销成本分摊记录，批量提报落库并同步缓存（来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityWareMapper）。 - se activity ware.jingbean c…

## 结构
#### [TRD-批次1-jd-sep]

- `se_activity_ware.promo_cost_detail`:活动商品促销成本分摊记录，批量提报落库并同步缓存（来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityWareMapper）。
- `se_activity_ware.jingbean_cost_detail`:活动商品京豆成本分摊记录，供新架构下单透传和结算写XML（来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityWareMapper）。
- `se_business.enable_daily_exchange_time`:租户是否开启每日兑换时间段开关（来源:TRD-2026-H1-1-京豆商城设计,代码已验证BusinessMapper）。
- `se_activity.daily_exchange_time_slots`:活动每日可兑时间段JSON，shop端创建/编辑活动时维护（来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityMapper）。
- `taskData.rollbackType`:sepsoa取消兑换任务持久化回滚类型，供异步handler和mall透传读取（来源:TRD-2026-H1-5-取消兑换回滚标识）。
- `se_ware_custom.ext_param.plusCooperatorSkuType`:plus异业商品模式，存量7需刷成1以支持手机号-手机号模式（来源:TRD-2026-H2-15-异业手机号模式）。
- `sep-es/se_activity_ware`:活动商品ES索引需随plusCooperatorSkuType刷数同步更新（来源:TRD-2026-H2-15-异业手机号模式）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/data-model.md#TRD-批次1-jd-sep` |
