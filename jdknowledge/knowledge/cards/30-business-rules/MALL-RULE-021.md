---
schema_version: 1
id: MALL-RULE-021
type: business-rule
title: 1.8plus及plus权益取消场景复用取消兑换入口，是否可取消与…
domain: mall
tags:
- 1.8plus及plus权益取消场景复用取消兑换入口
- 是否可取消与取消资格能力需在PRD中与plus侧接口对齐
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 1.8plus及plus权益取消场景复用取消兑换入口，是否可取消与取消资格能力需在PRD中与plus侧接口对齐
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
  legacy_id: fin-point-mall-R018
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 31
  legacy_end_line: 31
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderCommandApi.cancelExchange
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: rule
  trigger: TRD-批次1-fin-point-mall
  conclusion: 1.8plus及plus权益取消场景复用取消兑换入口，是否可取消与取消资格能力需在PRD中与plus侧接口对齐
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 1.8plus及plus权益取消场景复用取消兑换入口，是否可取消与…

## 定义
1.8plus及plus权益取消场景复用取消兑换入口，是否可取消与取消资格能力需在PRD中与plus侧接口对齐

## 结构
- [fin-point-mall-R018] `ExchangeOrderCommandApi.cancelExchange`:1.8plus及plus权益取消场景复用取消兑换入口，是否可取消与取消资格能力需在PRD中与plus侧接口对齐(来源:TRD-2025-Q4-1_8plus需求,代码已验证ExchangeOrderCommandApi.cancelExchange,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |
