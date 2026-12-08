---
schema_version: 1
id: SHOPPINGBEANS-RULE-006
type: business-rule
title: 退款也需写 ACF 台账，逆向不是只扣回积分
domain: shoppingbeans
tags:
- 退款也需写 ACF 台账
- 逆向不是只扣回积分
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
summary: 退款也需写 ACF 台账，逆向不是只扣回积分
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R005
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 退款也需写 ACF 台账，逆向不是只扣回积分
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退款也需写 ACF 台账，逆向不是只扣回积分

## 定义
退款也需写 ACF 台账，逆向不是只扣回积分

## 结构
- [admin.shoppingbeans.jd.local-R005] `RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore`：退款也需写 ACF 台账，逆向不是只扣回积分(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#业务规则要点` |
