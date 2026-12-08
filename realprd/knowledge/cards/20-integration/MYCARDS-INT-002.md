---
schema_version: 1
id: MYCARDS-INT-002
type: integration
title: my-cards · 上下游依赖
domain: my-cards
tags:
- 上下游依赖
- my-cards
- my-cards:上下游依赖
summary: 上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 上游输入 礼品卡数据服务 卡余额、充值信息、营销活动 稳定 上游输入 红包余额服务 赠金余额、红包列表、详情
  稳定 上游输入 膨胀金钱包 膨胀金列表/金额/转移操作 稳定 上游输入 白条红包服务 白条红…
confidence: tentative
source_refs:
- knowledge/product-facts/my-cards.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: my-cards:上下游依赖
  legacy_type: section
  legacy_path: product-facts/my-cards.md
  legacy_line: 31
  legacy_end_line: 41
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 上下游依赖

## 定义
上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 上游输入 礼品卡数据服务 卡余额、充值信息、营销活动 稳定 上游输入 红包余额服务 赠金余额、红包列表、详情 稳定 上游输入 膨胀金钱包 膨胀金列表/金额/转移操作 稳定 上游输入 白条红包服务 白条红…

## 结构
#### 上下游依赖

| 方向 | 系统/模块 | 交互内容 | 备注 |
|------|----------|---------|------|
| 上游输入 | 礼品卡数据服务 | 卡余额、充值信息、营销活动 | 稳定 |
| 上游输入 | 红包余额服务 | 赠金余额、红包列表、详情 | 稳定 |
| 上游输入 | 膨胀金钱包 | 膨胀金列表/金额/转移操作 | 稳定 |
| 上游输入 | 白条红包服务 | 白条红包余额/列表/详情 | 稳定 |
| 下游输出 | "我的京东"前端 | 卡列表、详情、充值入口 | — |
| 下游输出 | App端网关 | 适配同等能力 | — |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/my-cards.md#上下游依赖` |
