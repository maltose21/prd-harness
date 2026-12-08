---
schema_version: 1
id: SHOPDISPLAY-RULE-008
type: business-rule
title: shop-display · 8. 结果聚合与结果码（展示降级判定）
domain: shop-display
tags:
- '8.'
- 结果聚合与结果码
- 展示降级判定
- shop-display
- shop-display:8. 结果聚合与结果码（展示降级判定）
summary: 8. 结果聚合与结果码（展示降级判定） 单卡分支 buildResultWithData [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java buildResultWithData/497-530]
  - 余额、明细、扩展三者 任一 finish → 整体 finish=…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#8. 结果聚合与结果码（展示降级判定）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:8. 结果聚合与结果码（展示降级判定）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 191
  legacy_end_line: 207
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 8. 结果聚合与结果码（展示降级判定）
  conclusion: 8. 结果聚合与结果码（展示降级判定） 单卡分支 buildResultWithData [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java buildResultWithData/497-530]
    - 余额、明细、扩展三者 任一 finish → 整体 finish=…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 8. 结果聚合与结果码（展示降级判定）

## 定义
8. 结果聚合与结果码（展示降级判定） 单卡分支 buildResultWithData [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java buildResultWithData/497-530] - 余额、明细、扩展三者 任一 finish → 整体 finish=…

## 结构
#### 8. 结果聚合与结果码（展示降级判定）

##### 单卡分支 buildResultWithData
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java buildResultWithData/497-530]
- 余额、明细、扩展三者**任一 finish** → 整体 finish=true
- 默认 code=INCOMPLETE；三者全 SUCCESS → SUCCESS；三者全 SYSTEM_EXCEPTION → SYSTEM_EXCEPTION；任一 SYSTEM_DEGRADATION → 置 SUCCESS（降级视为成功展示）
- 出参填充：property(本金，资源标 LPK)、transactionRecordList(明细)、extMap(扩展)

##### 批量分支 buildPropertyVOList
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java buildPropertyVOList/430-486]
- 三路结果(礼品卡、红包、膨胀金)独立判定成功
- 礼品卡+红包均成功 → 合并为购物卡 PropertyVO（propertyMergeUtil.convertCardDTO2PropertyVO）
- 膨胀金成功 → 追加膨胀金 PropertyVO（资源标 EXPANSION）
- (礼品卡且红包成功) 或 膨胀金成功 → 整体成功；否则 SYSTEM_DEGRADATION

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#8. 结果聚合与结果码（展示降级判定）` |
