---
schema_version: 1
id: SHOPDISPLAY-INT-002
type: integration
title: shop-display · 上下游依赖
domain: shop-display
tags:
- 上下游依赖
- shop-display
- shop-display:上下游依赖
summary: 上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 上游输入 礼品卡系统 卡列表/本金/MID/cardTypeCode/submemberinfo 稳定 上游输入
  红包系统 赠金/过期时间 稳定 上游输入 激励系统 活动是否进行中/活动详情/充值档位…
confidence: tentative
source_refs:
- knowledge/product-facts/shop-display.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: shop-display:上下游依赖
  legacy_type: section
  legacy_path: product-facts/shop-display.md
  legacy_line: 40
  legacy_end_line: 50
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 上下游依赖

## 定义
上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 上游输入 礼品卡系统 卡列表/本金/MID/cardTypeCode/submemberinfo 稳定 上游输入 红包系统 赠金/过期时间 稳定 上游输入 激励系统 活动是否进行中/活动详情/充值档位…

## 结构
#### 上下游依赖

| 方向 | 系统/模块 | 交互内容 | 备注 |
|------|----------|---------|------|
| 上游输入 | 礼品卡系统 | 卡列表/本金/MID/cardTypeCode/submemberinfo | 稳定 |
| 上游输入 | 红包系统 | 赠金/过期时间 | 稳定 |
| 上游输入 | 激励系统 | 活动是否进行中/活动详情/充值档位 | 稳定 |
| 下游输出 | 店铺会员中心 | 总余额+卡明细 | QPS ~3000 |
| 下游输出 | 直播间挂件 | 是否有需入会活动+最优卡 | QPS ~9000 |
| 下游输出 | 充值落地页 | 最优充值活动详情 | — |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/shop-display.md#上下游依赖` |
