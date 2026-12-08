---
schema_version: 1
id: FINANCE-RULE-703
type: business-rule
title: writer-step-checklist · 消费写类（兑换提交…
domain: finance
tags:
- writer-step-checklist
- 消费写类（兑换提交/积分扣减/库存扣减）
- finance
- finance:writer-step-checklist.md#消费写类（兑换提交/积分扣减/库存扣减）
summary: 消费写类（兑换提交/积分扣减/库存扣减）
confidence: tentative
source_refs:
- domains/finance/knowledge/writer-step-checklist.md#消费写类（兑换提交/积分扣减/库存扣减）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:writer-step-checklist.md#消费写类（兑换提交/积分扣减/库存扣减）
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 50
  legacy_end_line: 59
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 消费写类（兑换提交/积分扣减/库存扣减）
  conclusion: 消费写类（兑换提交/积分扣减/库存扣减）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · 消费写类（兑换提交…

## 定义
消费写类（兑换提交/积分扣减/库存扣减）

## 结构
##### 消费写类（兑换提交/积分扣减/库存扣减）
- □ 幂等键（E6）：什么字段防重复扣减，重复请求返回什么
- □ 重复请求/重复MQ消费去重行为
- □ **库存预占vs实扣时机（STK1）；扣减前下限校验前置（STK2，库存≥兑换量，防超卖/为负）**
- □ 扣减顺序（CN1）：多资源先扣谁（典型"先占库存后扣积分"）、部分扣减、回滚退还顺序
- □ **缓存库存一致性（STK5）：缓存与主库同步时机/以谁为准/同步失败/对账——若有缓存层**
- □ 部分成功补偿（COMP1）
- □ 不可逆写校验前置+冲正（CN2，如先扣分后提单卡单→积分冲正）
- □ 每步职责归属（M9，含仓库）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#消费写类（兑换提交/积分扣减/库存扣减）` |
