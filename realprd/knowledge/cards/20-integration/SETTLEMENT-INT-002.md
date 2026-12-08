---
schema_version: 1
id: SETTLEMENT-INT-002
type: integration
title: settlement · 上下游依赖
domain: settlement
tags:
- 上下游依赖
- settlement
- settlement:上下游依赖
summary: 上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 上游调用方 结算中台 调卡中台统一入口扣卡类资产 正向链路 下游（计算+扣减） 礼品卡系统 分摊计算 + 扣本金
  + 多卡扣减顺序决策 核心依赖 下游（扣减） 红包系统 扣赠金（礼品卡赠金底层） 稳定…
confidence: tentative
source_refs:
- knowledge/product-facts/settlement.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: settlement:上下游依赖
  legacy_type: section
  legacy_path: product-facts/settlement.md
  legacy_line: 35
  legacy_end_line: 44
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# settlement · 上下游依赖

## 定义
上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 上游调用方 结算中台 调卡中台统一入口扣卡类资产 正向链路 下游（计算+扣减） 礼品卡系统 分摊计算 + 扣本金 + 多卡扣减顺序决策 核心依赖 下游（扣减） 红包系统 扣赠金（礼品卡赠金底层） 稳定…

## 结构
#### 上下游依赖

| 方向 | 系统/模块 | 交互内容 | 备注 |
|------|----------|---------|------|
| 上游调用方 | 结算中台 | 调卡中台统一入口扣卡类资产 | 正向链路 |
| 下游（计算+扣减） | 礼品卡系统 | 分摊计算 + 扣本金 + 多卡扣减顺序决策 | 核心依赖 |
| 下游（扣减） | 红包系统 | 扣赠金（礼品卡赠金底层） | 稳定 |
| 下游（扣减） | 礼品卡系统（E卡/赠卡扣减） | 扣E卡/赠卡 | 稳定 |
| 无关系 | 退款系统（聚宝盆） | 逆向退款直接对接底层，不经过卡中台 | 逆向链路 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/settlement.md#上下游依赖` |
