---
schema_version: 1
id: FINANCE-RULE-117
type: business-rule
title: 金额拆分两步算法：总数拆目标+普通/营销逐个拆，失败整单终止
domain: finance
tags:
- 金额拆分两步算法：总数拆目标+普通/营销逐个拆
- 失败整单终止
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 金额拆分统一走两步算法——第一步按"普通豆+营销豆"总数拆到各目标(SKU或费项)，第二步按剩余普通豆/营销豆逐个目标二次拆分，某一种豆拆完后剩余目标全部归另一种豆；拆分失败直接抛异常终止整单拆分而不是返回部分结果；全球购保留金额、子品平铺、按业务ID排序开关均在这一层透传，改拆分口径的PRD要核对这三项是否受影响(…
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R022
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 44
  legacy_end_line: 44
  last_verified_basis: legacy_last_verified
  code_anchor: BeanSplitUtil.splitAmountToNormalAndMarket
  source: code
  repo: jingbean-core
  rule_type: rule
  trigger: 代码同步2026-11-jingbean-core
  conclusion: 金额拆分统一走两步算法——第一步按"普通豆+营销豆"总数拆到各目标(SKU或费项)，第二步按剩余普通豆/营销豆逐个目标二次拆分，某一种豆拆完后剩余目标全部归另一种豆；拆分失败直接抛异常终止整单拆分而不是返回部分结果；全球购保留金额、子品平铺、按业务ID排序开关均在这一层透传，改拆分口径的PRD要核对这三项是否受影响(…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 金额拆分两步算法：总数拆目标+普通/营销逐个拆，失败整单终止

## 定义
金额拆分统一走两步算法——第一步按"普通豆+营销豆"总数拆到各目标(SKU或费项)，第二步按剩余普通豆/营销豆逐个目标二次拆分，某一种豆拆完后剩余目标全部归另一种豆；拆分失败直接抛异常终止整单拆分而不是返回部分结果；全球购保留金额、子品平铺、按业务ID排序开关均在这一层透传，改拆分口径的PRD要核对这三项是否受影响(…

## 结构
- [jingbean-core-R022] `BeanSplitUtil.splitAmountToNormalAndMarket`：金额拆分统一走两步算法——第一步按"普通豆+营销豆"总数拆到各目标(SKU或费项)，第二步按剩余普通豆/营销豆逐个目标二次拆分，某一种豆拆完后剩余目标全部归另一种豆；拆分失败直接抛异常终止整单拆分而不是返回部分结果；全球购保留金额、子品平铺、按业务ID排序开关均在这一层透传，改拆分口径的PRD要核对这三项是否受影响(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core` |
