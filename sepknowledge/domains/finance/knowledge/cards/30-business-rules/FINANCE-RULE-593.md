---
schema_version: 1
id: FINANCE-RULE-593
type: business-rule
title: TR9 身份×场景→标值映射
domain: finance
tags:
- TR9
- 身份
- 场景
- 标值映射用户承担
- 商家承担
- PLUS免邮三种运费模式
- 分别传哪些标
- finance
summary: 用户承担/商家承担/PLUS免邮三种运费模式，分别传哪些标、传不传 PLUS 减免标？身份判定错传后果分级（卡单/静默错算/事后调账）？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-TR9
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 38
  legacy_end_line: 38
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
  conclusion: 用户承担/商家承担/PLUS免邮三种运费模式，分别传哪些标、传不传 PLUS 减免标？身份判定错传后果分级（卡单/静默错算/事后调账）？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# TR9 身份×场景→标值映射

## 定义
用户承担/商家承担/PLUS免邮三种运费模式，分别传哪些标、传不传 PLUS 减免标？身份判定错传后果分级（卡单/静默错算/事后调账）？

## 结构
| TR9 | 身份×场景→标值映射 | 用户承担/商家承担/PLUS免邮三种运费模式，分别传哪些标、传不传 PLUS 减免标？身份判定错传后果分级（卡单/静默错算/事后调账）？ | 成本承担方错配、误传导致较大资损调账（真实坑）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★` |
