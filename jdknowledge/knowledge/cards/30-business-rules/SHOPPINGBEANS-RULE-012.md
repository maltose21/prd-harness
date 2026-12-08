---
schema_version: 1
id: SHOPPINGBEANS-RULE-012
type: business-rule
title: 退款扣豆计费消息发送前同样执行不计费过滤
domain: shoppingbeans
tags:
- 退款扣豆计费消息发送前同样执行不计费过滤
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
- 调价扣减
summary: 退款扣豆计费消息发送前同样执行不计费过滤；多倍返逆向还会从扩展备注中识别活动类型后决定是否发计费消息。
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R009
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: RefundAccountTaskWorkServiceImpl.sendDeductMqMessage
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 退款扣豆计费消息发送前同样执行不计费过滤；多倍返逆向还会从扩展备注中识别活动类型后决定是否发计费消息。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退款扣豆计费消息发送前同样执行不计费过滤

## 定义
退款扣豆计费消息发送前同样执行不计费过滤；多倍返逆向还会从扩展备注中识别活动类型后决定是否发计费消息。

## 结构
- [admin.shoppingbeans.jd.local-R009] `RefundAccountTaskWorkServiceImpl.sendDeductMqMessage`：退款扣豆计费消息发送前同样执行不计费过滤；多倍返逆向还会从扩展备注中识别活动类型后决定是否发计费消息。(来源:TRD-2025-Q1-14-超13月退款+TRD-2025-Q2-10-施坦威计费最终版,代码已验证RefundAccountTaskWorkServiceImpl.sendDeductMqMessage,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
