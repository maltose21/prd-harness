---
schema_version: 1
id: RECHARGE-INT-002
type: integration
title: recharge · 上下游依赖
domain: recharge
tags:
- 上下游依赖
- recharge
- recharge:上下游依赖
summary: 上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 上游输入 礼品卡下单服务 充值下单/获取支付链接/回滚 稳定 上游输入 超市卡充值服务 预占库存 稳定 上游输入
  红包核销服务 核销/冲正（转赠场景） 稳定 上游输入 资产账户服务 充值消费/交易回滚…
confidence: tentative
source_refs:
- knowledge/product-facts/recharge.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: recharge:上下游依赖
  legacy_type: section
  legacy_path: product-facts/recharge.md
  legacy_line: 70
  legacy_end_line: 80
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# recharge · 上下游依赖

## 定义
上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 上游输入 礼品卡下单服务 充值下单/获取支付链接/回滚 稳定 上游输入 超市卡充值服务 预占库存 稳定 上游输入 红包核销服务 核销/冲正（转赠场景） 稳定 上游输入 资产账户服务 充值消费/交易回滚…

## 结构
#### 上下游依赖

| 方向 | 系统/模块 | 交互内容 | 备注 |
|------|----------|---------|------|
| 上游输入 | 礼品卡下单服务 | 充值下单/获取支付链接/回滚 | 稳定 |
| 上游输入 | 超市卡充值服务 | 预占库存 | 稳定 |
| 上游输入 | 红包核销服务 | 核销/冲正（转赠场景） | 稳定 |
| 上游输入 | 资产账户服务 | 充值消费/交易回滚 | 稳定 |
| 上游输入 | 安全认证服务 | 实名校验 | 稳定 |
| 下游输出 | 前端 | 订单状态、支付链接 | — |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recharge.md#上下游依赖` |
