---
schema_version: 1
id: RECOMMENDATION-RULE-020
type: business-rule
title: recommendation · 模块概述
domain: recommendation
tags:
- 模块概述
- recommendation
- recommendation:模块概述
summary: 模块概述 - 职责 ：根据用户、商品、场景智能推荐最优充值档位，驱动"即买即用"增长 - 服务对象 ：结算页（即买即用）、商详页（卡权益楼层）、购物车 - 核心输入 ：用户pin、SKU列表、推荐场景标识、订单金额 - 核心输出
  ：推荐充值档位（金额、赠金、优惠信息） - 卡中台角色区分 ：第一次调用=数据供给（广查…
confidence: tentative
source_refs:
- knowledge/product-facts/recommendation.md#模块概述
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:模块概述
  legacy_type: section
  legacy_path: product-facts/recommendation.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 模块概述
  conclusion: 模块概述 - 职责 ：根据用户、商品、场景智能推荐最优充值档位，驱动"即买即用"增长 - 服务对象 ：结算页（即买即用）、商详页（卡权益楼层）、购物车 - 核心输入 ：用户pin、SKU列表、推荐场景标识、订单金额
    - 核心输出 ：推荐充值档位（金额、赠金、优惠信息） - 卡中台角色区分 ：第一次调用=数据供给（广查…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 模块概述

## 定义
模块概述 - 职责 ：根据用户、商品、场景智能推荐最优充值档位，驱动"即买即用"增长 - 服务对象 ：结算页（即买即用）、商详页（卡权益楼层）、购物车 - 核心输入 ：用户pin、SKU列表、推荐场景标识、订单金额 - 核心输出 ：推荐充值档位（金额、赠金、优惠信息） - 卡中台角色区分 ：第一次调用=数据供给（广查…

## 结构
#### 模块概述
- **职责**：根据用户、商品、场景智能推荐最优充值档位，驱动"即买即用"增长
- **服务对象**：结算页（即买即用）、商详页（卡权益楼层）、购物车
- **核心输入**：用户pin、SKU列表、推荐场景标识、订单金额
- **核心输出**：推荐充值档位（金额、赠金、优惠信息）
- **卡中台角色区分**：第一次调用=数据供给（广查可用卡），第二次调用=决策（指定卡推最优档位）；PK决策在即买即用中台，对卡中台是黑盒 [来源:PM口述 2026-06-03]
- **E卡与购物卡赠品差异**：E卡的赠品是E卡本身（赠品卡），购物卡的赠品是红包赠金。两者赠品类型完全不同，验资走不同系统 [来源:core层代码分析]
- **各卡种走不同激励活动配置位**：购物卡各卡种（超市卡、时尚卡、外卖卡、健康卡、家装卡、图书卡等）在激励系统中各有独立的活动配置位（即买即用和商详卡权益各一个），通过不同的配置位获取各自的档位配置。具体走固定/贴边/算法哪种策略由试金石实验和场景配置决定，不是硬编码在某个卡种上。E卡不走激励系统，走礼品卡系统获取活动档位 [来源:core层代码分析]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recommendation.md#模块概述` |
