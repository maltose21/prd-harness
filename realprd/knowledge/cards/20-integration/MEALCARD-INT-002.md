---
schema_version: 1
id: MEALCARD-INT-002
type: integration
title: meal-card · 上下游依赖
domain: meal-card
tags:
- 上下游依赖
- meal-card
- meal-card:上下游依赖
summary: 上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 下游（数据源） 礼品卡系统 可用卡列表/本金余额/到期清零 稳定 下游（数据源） 红包系统 赠金余额/到期清零
  稳定 下游（数据源） 激励系统 充值档位/活动信息 稳定 下游（数据源） 外部账务系统 月…
confidence: tentative
source_refs:
- knowledge/product-facts/meal-card.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: meal-card:上下游依赖
  legacy_type: section
  legacy_path: product-facts/meal-card.md
  legacy_line: 118
  legacy_end_line: 128
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 上下游依赖

## 定义
上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 下游（数据源） 礼品卡系统 可用卡列表/本金余额/到期清零 稳定 下游（数据源） 红包系统 赠金余额/到期清零 稳定 下游（数据源） 激励系统 充值档位/活动信息 稳定 下游（数据源） 外部账务系统 月…

## 结构
#### 上下游依赖

| 方向 | 系统/模块 | 交互内容 | 备注 |
|------|----------|---------|------|
| 下游（数据源） | 礼品卡系统 | 可用卡列表/本金余额/到期清零 | 稳定 |
| 下游（数据源） | 红包系统 | 赠金余额/到期清零 | 稳定 |
| 下游（数据源） | 激励系统 | 充值档位/活动信息 | 稳定 |
| 下游（数据源） | 外部账务系统 | 月卡次数查询 | 超级月卡专用 |
| 下游（数据源） | 饭卡SOA | 信用充值费用查询 / 月卡规则查询 | 稳定 |
| 相关系统 | 白条系统 | 代我充垫付/还款 | 不经过卡中台 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/meal-card.md#上下游依赖` |
