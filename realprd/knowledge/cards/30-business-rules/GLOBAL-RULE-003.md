---
schema_version: 1
id: GLOBAL-RULE-003
type: business-rule
title: global · 礼品卡系统完整卡类型体系
domain: global
tags:
- 礼品卡系统完整卡类型体系
- global
- global:礼品卡系统完整卡类型体系
summary: 礼品卡系统完整卡类型体系 礼品卡系统的分类维度：type → style → brandType × subBrandType [来源:礼品卡系统卡类型图 PM提供 2026-06-12] type brandType subBrandType
  卡种 卡中台subTypeId 是否参与推档位 ------ -----…
confidence: tentative
source_refs:
- knowledge/core/global.md#礼品卡系统完整卡类型体系
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:礼品卡系统完整卡类型体系
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 70
  legacy_end_line: 100
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 礼品卡系统完整卡类型体系
  conclusion: 礼品卡系统完整卡类型体系 礼品卡系统的分类维度：type → style → brandType × subBrandType [来源:礼品卡系统卡类型图 PM提供 2026-06-12] type brandType
    subBrandType 卡种 卡中台subTypeId 是否参与推档位 ------ -----…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 礼品卡系统完整卡类型体系

## 定义
礼品卡系统完整卡类型体系 礼品卡系统的分类维度：type → style → brandType × subBrandType [来源:礼品卡系统卡类型图 PM提供 2026-06-12] type brandType subBrandType 卡种 卡中台subTypeId 是否参与推档位 ------ -----…

## 结构
#### 礼品卡系统完整卡类型体系

> 礼品卡系统的分类维度：type → style → brandType × subBrandType [来源:礼品卡系统卡类型图 PM提供 2026-06-12]

| type | brandType | subBrandType | 卡种 | 卡中台subTypeId | 是否参与推档位 |
|------|-----------|-------------|------|----------------|-------------|
| 2 | 0 | 0 | 历史京东卡 | — | 否 |
| 3 | 0 | 0 | 京东E卡 | 3 | **是**（E卡路径） |
| 3 | 1 | 0/1/2 | 京品卡/储值赠卡/一次消费券 | — | 否 |
| 3 | 4 | 0 | 品牌储值卡 | — | 否 |
| 3 | 4 | 1 | 超市储值卡 | 1081 | **是**（购物卡路径） |
| 3 | 4 | 2 | 时尚购物卡(品牌购物卡) | 1082 | **是** |
| 3 | 4 | 3 | 外卖卡(京东饭卡) | 1084 | **是** |
| 3 | 4 | 4 | 京东健康卡购物卡 | 1085 | **是** |
| 3 | 4 | 5 | 京东家装卡 | 1086 | **是** |
| 3 | 4 | 6 | 图书购物卡 | 1087 | **是** |
| 3 | 4 | 7 | 健康品牌购物卡 | 1088 | **是** |
| 3 | 4 | 8 | 品牌饭卡 | 1089 | **是**（含代我充/月卡） |
| 3 | 4 | 9 | 跨境卡 | — | 否 |
| 3 | 4 | 10 | 京东员工饭卡 | 1090 | 否 |
| 3 | 4 | 11 | 企业B饭卡 | 1091 | 否 |
| 3 | 3 | 0-3 | 领货码系列 | — | 否 |
| 3 | 5 | 0 | 时珍卡 | — | 否 |
| 3 | 6 | 0/1 | E券系列 | — | 否 |
| 3 | 7 | 0/1/2 | 福粒系列 | — | 否 |
| 3 | 8 | 0 | 超市卡册 | — | 否 |

**卡中台推档位关注范围**：E卡(brandType=0) + brandType=4中的部分卡种（品牌储值卡、跨境卡、员工饭卡、企业B饭卡不参与推档位）[来源:代码分析 + PM确认 2026-06-12]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#礼品卡系统完整卡类型体系` |
