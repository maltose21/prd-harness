---
schema_version: 1
id: FINANCE-RULE-576
type: business-rule
title: system-overview · fin-point-mall（…
domain: finance
tags:
- system-overview
- fin-point-mall（新架构 D
- fin-point-mall
- finance
- finance:system-overview.md#fin-point-mall（新架构 DDD 兑换，承接灰度白名单内的兑换下单）[arch:fin-point-mall]
summary: fin-point-mall（新架构 DDD 兑换，承接灰度白名单内的兑换下单）fin-point-mall
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#fin-point-mall（新架构 DDD 兑换，承接灰度白名单内的兑换下单）[arch:fin-point-mall]
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#fin-point-mall（新架构 DDD 兑换，承接灰度白名单内的兑换下单）[arch:fin-point-mall]
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 41
  legacy_end_line: 61
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: fin-point-mall（新架构 DDD 兑换，承接灰度白名单内的兑换下单）[arch:fin-point-mall]
  conclusion: fin-point-mall（新架构 DDD 兑换，承接灰度白名单内的兑换下单）fin-point-mall
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · fin-point-mall（…

## 定义
fin-point-mall（新架构 DDD 兑换，承接灰度白名单内的兑换下单）fin-point-mall

## 结构
##### fin-point-mall（新架构 DDD 兑换，承接灰度白名单内的兑换下单）[arch:fin-point-mall]

| 模块 | 状态 | 说明 |
|------|------|------|
| 兑换订单 | 运行中 | 核心模块：提交/取消/查询/状态更新（Saga 编排）|
| 活动 | 运行中 | 活动查询和状态管理 |
| 活动商品 | 运行中 | 活动商品管理 |
| 积分 | 运行中 | 积分扣减/回滚（经门面落京豆账本，不经 jd-sep/sep-score）|
| 权益 | 运行中 | 权益商品发放和核销 |
| 库存 | 运行中 | 库存管理+分片（缓存预占、DB 异步对账）|
| 商品 | 运行中 | 商品基础信息 |
| 商铺 | 运行中 | 商铺查询 |
| 兑换限制 | 运行中 | 频次限制（活动/商品/用户级）|
| Saga 事务 | 运行中 | 事务执行上下文持久化和重试（3 个状态机：下单/取消/库存同步）|
| 第三方对接 | 运行中 | 封装支付/权益/VOP 等外部调用 |
| 令牌管理 | 运行中 | 兑换防重令牌 |
| 限制配置 | 运行中 | 兑换限制规则配置 |
| 商户计数器 | 运行中 | 商户维度业务统计 |
| 状态原因 | 运行中 | 兑换单状态变更原因追踪 |
| 商品分类 | 运行中 | 只读，数据来自 jd-sep |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#fin-point-mall（新架构 DDD 兑换，承接灰度白名单内的兑换下单）[arch:fin-point-mall]` |
