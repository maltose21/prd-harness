---
schema_version: 1
id: FINANCE-RULE-027
type: business-rule
title: 不可取消的商品类型严格遵守
domain: finance
tags:
- 不可取消的商品类型严格遵守
- 已发放的虚拟资产
- 优惠券已到账
- 权益已领取
- 京豆已发放
- finance
- ExchangeWareTypeEnum.canCancelExchange
- finance-C4
summary: 优惠券、权益商品、虚拟商品、京豆等标记为 CANNOT CANCEL 的商品类型，在任何场景下不得允许取消；已发放的虚拟资产（优惠券已到账、权益已领取、京豆已发放）无法回收
confidence: tentative
source_refs:
- domains/finance/knowledge/constitution.md#constitution
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-C4
  legacy_type: principle
  legacy_path: domains/finance/knowledge/constitution.md
  legacy_line: 22
  legacy_end_line: 25
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeWareTypeEnum.canCancelExchange
  rule_type: principle
  trigger: constitution
  conclusion: 优惠券、权益商品、虚拟商品、京豆等标记为 CANNOT CANCEL 的商品类型，在任何场景下不得允许取消；已发放的虚拟资产（优惠券已到账、权益已领取、京豆已发放）无法回收
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 不可取消的商品类型严格遵守

## 定义
优惠券、权益商品、虚拟商品、京豆等标记为 CANNOT CANCEL 的商品类型，在任何场景下不得允许取消；已发放的虚拟资产（优惠券已到账、权益已领取、京豆已发放）无法回收

## 结构
##### C4: 不可取消的商品类型严格遵守
- **规则**：优惠券、权益商品、虚拟商品、京豆等标记为 CANNOT_CANCEL 的商品类型，在任何场景下不得允许取消
- **Why**：已发放的虚拟资产（优惠券已到账、权益已领取、京豆已发放）无法回收
- **来源**：[from:fin-point-mall代码] ExchangeWareTypeEnum.canCancelExchange

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/constitution.md#constitution` |
