---
schema_version: 1
id: SHOPPINGBEANS-INT-007
type: integration
title: admin.shoppingbeans.jd.local · ca…（7）
domain: shoppingbeans
tags:
- capabilities
- C4. PLUS人群多倍返
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#C4. PLUS人群多倍返
summary: C4. PLUS人群多倍返 - 业务说明：多倍返活动支持人群类型设置，PLUS用户与全部人群/非PLUS+PLUS规则分开计算，预返结果合并进品牌/多倍返返回结构。（来源:TRD-2025-Q2-34-plus多倍返需求设计,代码已验证ShoppingBeansRebateServiceImpl.addRebateA…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C4. PLUS人群多倍返
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#C4. PLUS人群多倍返
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 43
  legacy_end_line: 48
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  upstream: admin.shoppingbeans.jd.local
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · ca…（7）

## 定义
C4. PLUS人群多倍返 - 业务说明：多倍返活动支持人群类型设置，PLUS用户与全部人群/非PLUS+PLUS规则分开计算，预返结果合并进品牌/多倍返返回结构。（来源:TRD-2025-Q2-34-plus多倍返需求设计,代码已验证ShoppingBeansRebateServiceImpl.addRebateA…

## 结构
##### C4. PLUS人群多倍返

- 业务说明：多倍返活动支持人群类型设置，PLUS用户与全部人群/非PLUS+PLUS规则分开计算，预返结果合并进品牌/多倍返返回结构。（来源:TRD-2025-Q2-34-plus多倍返需求设计,代码已验证ShoppingBeansRebateServiceImpl.addRebateActivityRule/RebatePredictPointsHandler.calcPoints）
- upstream：商家端活动配置、购物返豆后台活动配置、预返接口调用方。（来源:TRD-2025-Q2-34-plus多倍返上线,业务描述未代码确认）
- downstream：`rebate_activity_rule.population_type`、活动ext中的PLUS额外返豆值、预返返回来源类型。（来源:TRD-2025-Q2-34-plus多倍返需求设计,代码已验证RebateActivityRuleCacheVo/RebateActivityCalcModel）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C4. PLUS人群多倍返` |
