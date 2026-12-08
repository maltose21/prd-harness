---
schema_version: 1
id: FINANCE-RULE-052
type: business-rule
title: 订单返豆自营POP判定用商品标快照
domain: finance
tags:
- 订单返豆自营POP判定用商品标快照
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: 订单后返豆活动按规则过滤自营/POP 商品时，优先取订单商品行快照中的经营模式商品标判定，快照无商品标的存量历史订单回退按商品号段判定；评论等无订单快照的任务场景没有商品标可用，仍按号段口径判定，PRD 涉及订单返豆商品范围时需按双口径描述
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#代码同步2026-11-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa-R018
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 38
  legacy_end_line: 38
  last_verified_basis: legacy_last_verified
  code_anchor: JpeasTaskServiceBase.filterPinAndProduct
  source: code
  repo: jifen-soa
  rule_type: rule
  trigger: 代码同步2026-11-jifen-soa
  conclusion: 订单后返豆活动按规则过滤自营/POP 商品时，优先取订单商品行快照中的经营模式商品标判定，快照无商品标的存量历史订单回退按商品号段判定；评论等无订单快照的任务场景没有商品标可用，仍按号段口径判定，PRD 涉及订单返豆商品范围时需按双口径描述
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 订单返豆自营POP判定用商品标快照

## 定义
订单后返豆活动按规则过滤自营/POP 商品时，优先取订单商品行快照中的经营模式商品标判定，快照无商品标的存量历史订单回退按商品号段判定；评论等无订单快照的任务场景没有商品标可用，仍按号段口径判定，PRD 涉及订单返豆商品范围时需按双口径描述

## 结构
- [jifen-soa-R018] `JpeasTaskServiceBase.filterPinAndProduct`：订单后返豆活动按规则过滤自营/POP 商品时，优先取订单商品行快照中的经营模式商品标判定，快照无商品标的存量历史订单回退按商品号段判定；评论等无订单快照的任务场景没有商品标可用，仍按号段口径判定，PRD 涉及订单返豆商品范围时需按双口径描述(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#代码同步2026-11-jifen-soa` |
