---
schema_version: 1
id: FINANCE-RULE-643
type: business-rule
title: STK9 跨仓/跨池库存搬迁原子性（横向）
domain: finance
tags:
- STK9
- 跨仓
- 跨池库存搬迁原子性
- 横向
- 一笔操作同时动两个独立库存池
- 原仓释放
- 新仓重占
- finance
summary: 一笔操作同时动两个独立库存池（原仓释放+新仓重占，如改地址换仓）时如何保证原子？顺序（先占新后放原 防蒸发 / 先放原后占新 防双占）？"原仓已放新仓没占上"的库存蒸发、"两仓都占"的重复占如何防？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-STK9
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 218
  legacy_end_line: 218
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
  conclusion: 一笔操作同时动两个独立库存池（原仓释放+新仓重占，如改地址换仓）时如何保证原子？顺序（先占新后放原 防蒸发 / 先放原后占新 防双占）？"原仓已放新仓没占上"的库存蒸发、"两仓都占"的重复占如何防？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# STK9 跨仓/跨池库存搬迁原子性（横向）

## 定义
一笔操作同时动两个独立库存池（原仓释放+新仓重占，如改地址换仓）时如何保证原子？顺序（先占新后放原 防蒸发 / 先放原后占新 防双占）？"原仓已放新仓没占上"的库存蒸发、"两仓都占"的重复占如何防？

## 结构
| STK9 | 跨仓/跨池库存搬迁原子性（横向）| 一笔操作同时动两个独立库存池（原仓释放+新仓重占，如改地址换仓）时如何保证原子？顺序（先占新后放原 防蒸发 / 先放原后占新 防双占）？"原仓已放新仓没占上"的库存蒸发、"两仓都占"的重复占如何防？ | 库存蒸发或重复占（跨仓场景）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★` |
