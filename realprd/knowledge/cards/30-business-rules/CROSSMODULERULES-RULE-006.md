---
schema_version: 1
id: CROSSMODULERULES-RULE-006
type: business-rule
title: cross-module-rules · 五、E卡 vs 购物卡的…
domain: cross-module-rules
tags:
- 五
- E卡
- vs
- 购物卡的跨模块路径差异
- cross-module-rules
- cross-module-rules:五、E卡 vs 购物卡的跨模块路径差异
summary: 五、E卡 vs 购物卡的跨模块路径差异 PRD 撰写时涉及 E卡或购物卡需求，逐行确认路径差异。 环节 E卡路径 购物卡路径 ------ -------- ----------- 推荐-查档位 礼品卡系统 激励系统 推荐-赠品类型
  赠卡（E卡本身） 赠金（红包） 推荐-验资 礼品卡促销token校验 红包领取资格校…
confidence: tentative
source_refs:
- knowledge/domain/cross-module-rules.md#五、E卡 vs 购物卡的跨模块路径差异
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: cross-module-rules:五、E卡 vs 购物卡的跨模块路径差异
  legacy_type: section
  legacy_path: domain/cross-module-rules.md
  legacy_line: 77
  legacy_end_line: 92
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 五、E卡 vs 购物卡的跨模块路径差异
  conclusion: 五、E卡 vs 购物卡的跨模块路径差异 PRD 撰写时涉及 E卡或购物卡需求，逐行确认路径差异。 环节 E卡路径 购物卡路径 ------ -------- ----------- 推荐-查档位 礼品卡系统 激励系统
    推荐-赠品类型 赠卡（E卡本身） 赠金（红包） 推荐-验资 礼品卡促销token校验 红包领取资格校…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# cross-module-rules · 五、E卡 vs 购物卡的…

## 定义
五、E卡 vs 购物卡的跨模块路径差异 PRD 撰写时涉及 E卡或购物卡需求，逐行确认路径差异。 环节 E卡路径 购物卡路径 ------ -------- ----------- 推荐-查档位 礼品卡系统 激励系统 推荐-赠品类型 赠卡（E卡本身） 赠金（红包） 推荐-验资 礼品卡促销token校验 红包领取资格校…

## 结构
#### 五、E卡 vs 购物卡的跨模块路径差异

> PRD 撰写时涉及 E卡或购物卡需求，逐行确认路径差异。

| 环节 | E卡路径 | 购物卡路径 |
|------|--------|-----------|
| 推荐-查档位 | 礼品卡系统 | 激励系统 |
| 推荐-赠品类型 | 赠卡（E卡本身） | 赠金（红包） |
| 推荐-验资 | 礼品卡促销token校验 | 红包领取资格校验 |
| 推荐-新人标触发 | 直接触发 | 需命中试金石实验 |
| 推荐-提单校验 | 按活动规则ID匹配 | 按金额一致匹配 |
| 充值-预占 | 不走激励预占(⚠️待确认) | 走激励预占 |
| 结算-抵扣优先级 | 优先赠卡 | 按卡种不同 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/cross-module-rules.md#五、E卡 vs 购物卡的跨模块路径差异` |
