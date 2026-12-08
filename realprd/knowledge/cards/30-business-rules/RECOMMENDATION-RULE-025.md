---
schema_version: 1
id: RECOMMENDATION-RULE-025
type: business-rule
title: recommendation · 历史坑与已排除方案
domain: recommendation
tags:
- 历史坑与已排除方案
- recommendation
- recommendation:历史坑与已排除方案
summary: 历史坑与已排除方案 - 推荐场景多（12+），每种有独立策略，新增场景时容易和已有场景逻辑冲突 - 即买即用第一次调用数据不够精确，所以结算必须第二次调用做完整校验 [来源:PM口述 2026-06-03] - 即买即用分两步：
  推卡 （第一次调用）全量返回不做筛选， 推档位 （第二次调用）需根据新/老用户做档位计算…
confidence: tentative
source_refs:
- knowledge/product-facts/recommendation.md#历史坑与已排除方案
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:历史坑与已排除方案
  legacy_type: section
  legacy_path: product-facts/recommendation.md
  legacy_line: 116
  legacy_end_line: 123
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 历史坑与已排除方案
  conclusion: 历史坑与已排除方案 - 推荐场景多（12+），每种有独立策略，新增场景时容易和已有场景逻辑冲突 - 即买即用第一次调用数据不够精确，所以结算必须第二次调用做完整校验 [来源:PM口述 2026-06-03] - 即买即用分两步：
    推卡 （第一次调用）全量返回不做筛选， 推档位 （第二次调用）需根据新/老用户做档位计算…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 历史坑与已排除方案

## 定义
历史坑与已排除方案 - 推荐场景多（12+），每种有独立策略，新增场景时容易和已有场景逻辑冲突 - 即买即用第一次调用数据不够精确，所以结算必须第二次调用做完整校验 [来源:PM口述 2026-06-03] - 即买即用分两步： 推卡 （第一次调用）全量返回不做筛选， 推档位 （第二次调用）需根据新/老用户做档位计算…

## 结构
#### 历史坑与已排除方案

- 推荐场景多（12+），每种有独立策略，新增场景时容易和已有场景逻辑冲突
- 即买即用第一次调用数据不够精确，所以结算必须第二次调用做完整校验 [来源:PM口述 2026-06-03]
- 即买即用分两步：**推卡**（第一次调用）全量返回不做筛选，**推档位**（第二次调用）需根据新/老用户做档位计算。两步职责不同 [来源:PM确认 2026-06-09]
- E卡和购物卡验资路径完全不同，容易混淆 [来源:PRD纠错 2026-06-11]
- 部分推荐策略组合（查询+推荐组合策略、严选模式策略）不包含新人标逻辑，即使配置了新人优惠档位，这些策略也不会区分新老用户。新增涉及新人优惠的需求时，必须确认目标策略是否支持新人标 [来源:core层代码分析]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recommendation.md#历史坑与已排除方案` |
