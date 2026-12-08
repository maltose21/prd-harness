---
schema_version: 1
id: MALL-RULE-012
type: business-rule
title: 取消兑换新增rollbackType，DEFAULT回收权益且退积…
domain: mall
tags:
- 取消兑换新增rollbackType
- DEFAULT回收权益且退积分
- ONLY_POINT仅退积分且不作废权益
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 取消兑换新增 rollbackType ， DEFAULT 回收权益且退积分， ONLY POINT 仅退积分且不作废权益
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R009
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderCommandApiImpl.cancelExchange
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: rule
  trigger: TRD-批次1-fin-point-mall
  conclusion: 取消兑换新增 rollbackType ， DEFAULT 回收权益且退积分， ONLY POINT 仅退积分且不作废权益
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 取消兑换新增rollbackType，DEFAULT回收权益且退积…

## 定义
取消兑换新增 rollbackType ， DEFAULT 回收权益且退积分， ONLY POINT 仅退积分且不作废权益

## 结构
- [fin-point-mall-R009] `ExchangeOrderCommandApiImpl.cancelExchange`:取消兑换新增`rollbackType`，`DEFAULT`回收权益且退积分，`ONLY_POINT`仅退积分且不作废权益(来源:TRD-2026-H1-5-取消兑换回滚标识,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |
