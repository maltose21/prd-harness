---
schema_version: 1
id: MEALCARD-RULE-017
type: business-rule
title: meal-card · 超级月卡即买即用 vs 普通即买即用差异
domain: meal-card
tags:
- 超级月卡即买即用
- vs
- 普通即买即用差异
- meal-card
- meal-card:超级月卡即买即用 vs 普通即买即用差异
summary: 超级月卡即买即用 vs 普通即买即用差异 差异点 普通即买即用 超级月卡即买即用 -------- ----------- ------------- 月卡账户查询 无 并行查外部账务系统获取月卡次数 推荐档位范围 固定/贴边/算法混合
  只走代我充档位，不混合固定档位 验资步骤 无额外验资 本金校验+赠金发放校验都需…
confidence: tentative
source_refs:
- knowledge/product-facts/meal-card.md#超级月卡即买即用 vs 普通即买即用差异
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:超级月卡即买即用 vs 普通即买即用差异
  legacy_type: section
  legacy_path: product-facts/meal-card.md
  legacy_line: 72
  legacy_end_line: 83
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 超级月卡即买即用 vs 普通即买即用差异
  conclusion: 超级月卡即买即用 vs 普通即买即用差异 差异点 普通即买即用 超级月卡即买即用 -------- ----------- ------------- 月卡账户查询 无 并行查外部账务系统获取月卡次数 推荐档位范围
    固定/贴边/算法混合 只走代我充档位，不混合固定档位 验资步骤 无额外验资 本金校验+赠金发放校验都需…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 超级月卡即买即用 vs 普通即买即用差异

## 定义
超级月卡即买即用 vs 普通即买即用差异 差异点 普通即买即用 超级月卡即买即用 -------- ----------- ------------- 月卡账户查询 无 并行查外部账务系统获取月卡次数 推荐档位范围 固定/贴边/算法混合 只走代我充档位，不混合固定档位 验资步骤 无额外验资 本金校验+赠金发放校验都需…

## 结构
#### 超级月卡即买即用 vs 普通即买即用差异

| 差异点 | 普通即买即用 | 超级月卡即买即用 |
|--------|-----------|-------------|
| 月卡账户查询 | 无 | 并行查外部账务系统获取月卡次数 |
| 推荐档位范围 | 固定/贴边/算法混合 | 只走代我充档位，不混合固定档位 |
| 验资步骤 | 无额外验资 | 本金校验+赠金发放校验都需通过 |
| 用户感知 | 用户可见推荐，主动选择 | 用户完全无感知 |
| 结果额外信息 | 标准推荐结果 | 额外携带月卡次数信息 |

[来源:PM口述 2026-06-04]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/meal-card.md#超级月卡即买即用 vs 普通即买即用差异` |
