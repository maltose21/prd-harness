---
schema_version: 1
id: RECOMMENDATION-INT-003
type: integration
title: recommendation · 上下游依赖
domain: recommendation
tags:
- 上下游依赖
- recommendation
- recommendation:上下游依赖
summary: 上下游依赖 方向 系统/模块 交互内容 ------ ---------- --------- 上游调用方 即买即用中台 第一次调用：查可用卡+余额+档位 上游调用方 结算中台 第二次调用：指定卡推最优档位 上游调用方 到手价中台
  商详卡权益楼层数据 下游（数据源） 礼品卡系统 可用卡列表+MID+可用SKU+本金余…
confidence: tentative
source_refs:
- knowledge/product-facts/recommendation.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: recommendation:上下游依赖
  legacy_type: section
  legacy_path: product-facts/recommendation.md
  legacy_line: 102
  legacy_end_line: 115
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 上下游依赖

## 定义
上下游依赖 方向 系统/模块 交互内容 ------ ---------- --------- 上游调用方 即买即用中台 第一次调用：查可用卡+余额+档位 上游调用方 结算中台 第二次调用：指定卡推最优档位 上游调用方 到手价中台 商详卡权益楼层数据 下游（数据源） 礼品卡系统 可用卡列表+MID+可用SKU+本金余…

## 结构
#### 上下游依赖

| 方向 | 系统/模块 | 交互内容 |
|------|----------|---------|
| 上游调用方 | 即买即用中台 | 第一次调用：查可用卡+余额+档位 |
| 上游调用方 | 结算中台 | 第二次调用：指定卡推最优档位 |
| 上游调用方 | 到手价中台 | 商详卡权益楼层数据 |
| 下游（数据源） | 礼品卡系统 | 可用卡列表+MID+可用SKU+本金余额+E卡活动档位+促销token校验 |
| 下游（数据源） | 红包系统 | 赠金余额（按卡MID）+ 红包领取资格校验（仅购物卡） |
| 下游（数据源） | 激励系统 | 购物卡充值档位+预占库存 |
| 下游（数据源） | 营销标签系统 | 新人标校验 |
| 下游（数据源） | AI算法服务 | 价格预测 |
| 相关系统 | 即买即用中台 | 权益PK决策（对卡中台黑盒） |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recommendation.md#上下游依赖` |
