---
schema_version: 1
id: WARESTOCK-RULE-058
type: business-rule
title: 类型编号体系存在历史调整：编号 4、5 两类已移除，编号 9 为空…
domain: ware-stock
tags:
- 商品库存
- ware-stock
- ware-stock-responsibilities-014
summary: 类型编号体系存在历史调整：编号 4、5 两类已移除 ，编号 9 为空缺编号（非"废弃"） （更正旧表述「4/5/9 已废弃」） [arch:jd-sep] [from:代码]
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/responsibilities.md#商品类型体系（归属与新架构覆盖）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-responsibilities-014
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/responsibilities.md
  legacy_line: 40
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 商品类型体系（归属与新架构覆盖）
  conclusion: 类型编号体系存在历史调整：编号 4、5 两类已移除 ，编号 9 为空缺编号（非"废弃"） （更正旧表述「4/5/9 已废弃」） [arch:jd-sep] [from:代码]
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 类型编号体系存在历史调整：编号 4、5 两类已移除，编号 9 为空…

## 定义
类型编号体系存在历史调整：编号 4、5 两类已移除 ，编号 9 为空缺编号（非"废弃"） （更正旧表述「4/5/9 已废弃」） [arch:jd-sep] [from:代码]

## 结构
| 类型编号体系存在历史调整：编号 **4、5 两类已移除**，编号 **9 为空缺编号（非"废弃"）**（更正旧表述「4/5/9 已废弃」）| `[arch:jd-sep]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/responsibilities.md#商品类型体系（归属与新架构覆盖）` |
