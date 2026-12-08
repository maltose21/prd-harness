---
schema_version: 1
id: FINANCE-RULE-583
type: business-rule
title: system-overview · 积分/资产系统（京豆余额：分层…
domain: finance
tags:
- system-overview
- 积分/资产系统（京豆余额：分层模型）
- finance
- finance:system-overview.md#积分/资产系统（京豆余额：分层模型）
summary: 积分/资产系统（京豆余额：分层模型）
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#积分/资产系统（京豆余额：分层模型）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#积分/资产系统（京豆余额：分层模型）
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 145
  legacy_end_line: 154
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 积分/资产系统（京豆余额：分层模型）
  conclusion: 积分/资产系统（京豆余额：分层模型）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 积分/资产系统（京豆余额：分层…

## 定义
积分/资产系统（京豆余额：分层模型）

## 结构
##### 积分/资产系统（京豆余额：分层模型）

> 旧"外部积分系统 积分扣减/回滚（多渠道）"已废弃。积分/京豆扣减不是黑盒，而是**门面 → 账本**分层：积分商城各链路统一经门面 jifen-soa，由门面转调账本 jingbean-core 最终落账。[from:代码]

| 系统 | 职责 | 交互方式 |
|------|------|---------|
| 京豆门面 jifen-soa [arch:jifen-soa] | 积分/京豆 发放/扣减/查询/回滚 的业务化入口（积分商城调京豆的唯一入口），自身不持余额 | RPC |
| 京豆账本 jingbean-core [arch:jingbean-core] | C 端用户京豆余额最终落账（分表 + 乐观锁扣减），京豆计价场景的扣减最终落到这（非京豆租户落各自会员积分系统）| 经门面转调 |
| 优惠券系统 | 优惠券发放 | RPC |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#积分/资产系统（京豆余额：分层模型）` |
