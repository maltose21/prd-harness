---
schema_version: 1
id: RECOMMENDATION-RULE-023
type: business-rule
title: recommendation · 提单校验（推档位结果回传验证）
domain: recommendation
tags:
- 提单校验
- 推档位结果回传验证
- recommendation
- recommendation:提单校验（推档位结果回传验证）
summary: 提单校验（推档位结果回传验证） 用户选择充值档位后提交订单时，系统需要校验提交的档位信息与推档位阶段返回的档位信息一致，防止篡改。E卡和购物卡的校验方式不同：[来源:core层代码分析] 卡种 匹配方式 说明 ------ ---------
  ------ E卡 按活动规则ID匹配 提单时传入推档位返回的规则ID，后…
confidence: tentative
source_refs:
- knowledge/product-facts/recommendation.md#提单校验（推档位结果回传验证）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:提单校验（推档位结果回传验证）
  legacy_type: section
  legacy_path: product-facts/recommendation.md
  legacy_line: 76
  legacy_end_line: 86
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 提单校验（推档位结果回传验证）
  conclusion: 提单校验（推档位结果回传验证） 用户选择充值档位后提交订单时，系统需要校验提交的档位信息与推档位阶段返回的档位信息一致，防止篡改。E卡和购物卡的校验方式不同：[来源:core层代码分析] 卡种 匹配方式 说明 ------
    --------- ------ E卡 按活动规则ID匹配 提单时传入推档位返回的规则ID，后…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 提单校验（推档位结果回传验证）

## 定义
提单校验（推档位结果回传验证） 用户选择充值档位后提交订单时，系统需要校验提交的档位信息与推档位阶段返回的档位信息一致，防止篡改。E卡和购物卡的校验方式不同：[来源:core层代码分析] 卡种 匹配方式 说明 ------ --------- ------ E卡 按活动规则ID匹配 提单时传入推档位返回的规则ID，后…

## 结构
#### 提单校验（推档位结果回传验证）

用户选择充值档位后提交订单时，系统需要校验提交的档位信息与推档位阶段返回的档位信息一致，防止篡改。E卡和购物卡的校验方式不同：[来源:core层代码分析]

| 卡种 | 匹配方式 | 说明 |
|------|---------|------|
| E卡 | 按活动规则ID匹配 | 提单时传入推档位返回的规则ID，后端按该ID精确匹配到具体档位 |
| 购物卡 | 按金额一致匹配 | 提单时传入充值金额+赠金金额，后端验证这两个金额与推档位结果一致 |

> 注意：两种匹配方式的差异意味着，新增或修改提单校验逻辑时，必须分别考虑E卡和购物卡两条路径。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recommendation.md#提单校验（推档位结果回传验证）` |
