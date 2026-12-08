---
schema_version: 1
id: RECOMMENDATION-RULE-011
type: business-rule
title: recommendation · 档位筛选开关（stepFilte…
domain: recommendation
tags:
- 档位筛选开关
- stepFilterFlag
- recommendation
- recommendation:档位筛选开关（stepFilterFlag）
summary: 档位筛选开关（stepFilterFlag） - ExpKeyConstants.STEP FILTER FLAG = "stepFilterFlag" - 2026-11 起已是全部推档位策略统一行为 ：CardMix/Simple/GroupRecommend/CardRight/ShoppingCardRech…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#档位筛选开关（stepFilterFlag）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:档位筛选开关（stepFilterFlag）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 190
  legacy_end_line: 194
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 档位筛选开关（stepFilterFlag）
  conclusion: 档位筛选开关（stepFilterFlag） - ExpKeyConstants.STEP FILTER FLAG = "stepFilterFlag" - 2026-11 起已是全部推档位策略统一行为 ：CardMix/Simple/GroupRecommend/CardRight/ShoppingCardRech…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 档位筛选开关（stepFilte…

## 定义
档位筛选开关（stepFilterFlag） - ExpKeyConstants.STEP FILTER FLAG = "stepFilterFlag" - 2026-11 起已是全部推档位策略统一行为 ：CardMix/Simple/GroupRecommend/CardRight/ShoppingCardRech…

## 结构
#### 档位筛选开关（stepFilterFlag）

- `ExpKeyConstants.STEP_FILTER_FLAG = "stepFilterFlag"`
- **2026-11 起已是全部推档位策略统一行为**：CardMix/Simple/GroupRecommend/CardRight/ShoppingCardRechargeInfoStrategy（存量）+ 提单校验 `ShoppingCardRechargeInfoCheckStrategy`（本次新增，#349）均将此 key 设为 `true` 传入激励查询，触发激励侧档位过滤逻辑。提单校验查档位也走档位过滤 [core:代码分析 2026-11 ShoppingCardRechargeInfoCheckStrategy.java:349, ShoppingCardRechargeInfoStrategy.java:234, CardMixRecommendForPDPStrategy.java:1261, GroupRecommendRechargeInfoStrategy.java:740]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#档位筛选开关（stepFilterFlag）` |
