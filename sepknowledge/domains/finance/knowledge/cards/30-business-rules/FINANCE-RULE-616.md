---
schema_version: 1
id: FINANCE-RULE-616
type: business-rule
title: CN11 跨域资源扣减编排（序列含外部系统步骤）
domain: finance
tags:
- CN11
- 跨域资源扣减编排
- 序列含外部系统步骤
- 扣减序列里是否嵌了
- 积分商城不控的外部步骤
- 如现金支付走京东支付平台
- 以什么为实扣分界
- finance
summary: 扣减序列里是否嵌了 积分商城不控的外部步骤 （如现金支付走京东支付平台）？以什么为实扣分界（如外部支付成功回调才实扣积分/库存）？外部不回调/超时如何收口？外部成功但本域实扣失败如何冲正（本域冲正+外部退现金走支付平台）？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#消费/核销类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-CN11
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 115
  legacy_end_line: 115
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 消费/核销类因子
  conclusion: 扣减序列里是否嵌了 积分商城不控的外部步骤 （如现金支付走京东支付平台）？以什么为实扣分界（如外部支付成功回调才实扣积分/库存）？外部不回调/超时如何收口？外部成功但本域实扣失败如何冲正（本域冲正+外部退现金走支付平台）？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# CN11 跨域资源扣减编排（序列含外部系统步骤）

## 定义
扣减序列里是否嵌了 积分商城不控的外部步骤 （如现金支付走京东支付平台）？以什么为实扣分界（如外部支付成功回调才实扣积分/库存）？外部不回调/超时如何收口？外部成功但本域实扣失败如何冲正（本域冲正+外部退现金走支付平台）？

## 结构
| CN11 | 跨域资源扣减编排（序列含外部系统步骤）| 扣减序列里是否嵌了**积分商城不控的外部步骤**（如现金支付走京东支付平台）？以什么为实扣分界（如外部支付成功回调才实扣积分/库存）？外部不回调/超时如何收口？外部成功但本域实扣失败如何冲正（本域冲正+外部退现金走支付平台）？ | 跨域序列断裂：钱收了货没扣/货扣了钱没收 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#消费/核销类因子` |
