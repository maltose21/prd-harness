---
schema_version: 1
id: FINANCE-RULE-588
type: business-rule
title: thinking-factors · 多策略类因子（补充：MS7-…
domain: finance
tags:
- thinking-factors
- 多策略类因子（补充：MS7-MS8 积分
- E8
- G4
- MS7
- MS8
- TR9
- finance
summary: 多策略类因子（补充：MS7-MS8 积分商城专属）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#多策略类因子（补充：MS7-MS8 积分商城专属）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-596
- FINANCE-RULE-589
- FINANCE-RULE-590
- FINANCE-RULE-593
fields:
  legacy_id: finance:thinking-factors.md#多策略类因子（补充：MS7-MS8 积分商城专属）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 17
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 多策略类因子（补充：MS7-MS8 积分商城专属）
  conclusion: 多策略类因子（补充：MS7-MS8 积分商城专属）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 多策略类因子（补充：MS7-…

## 定义
多策略类因子（补充：MS7-MS8 积分商城专属）

## 结构
##### 多策略类因子（补充：MS7-MS8 积分商城专属）

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| MS7 | 指定价订单绕过促销引擎 | 兑换价低于京东价时是否走"指定价直传"绕过促销引擎（不建促销/不传促销id/订单只带一个指定价）？绕过的代价（不支持下单比价、采销无感知）如何补偿通知？ | 采销对低价无感知、丢比价能力且无告知 |
| MS8 | PLUS会员身份横切叠加（MEMBER-OVERLAY）| PLUS身份对运费免邮/积分翻倍/发券是横切叠加而非独立分群？叠加时走权益包结算（不能简单传0/翻倍）？非PLUS与PLUS的同场景行为差异矩阵？ | 会员权益与普通逻辑混算、成本记错主体 |

> **💡 MS7 理想示例**：如果 PM 写了会长这样 —— "兑换价 < 后台京东价时走指定价订单：不调促销引擎、不传促销id、订单只带指定价格。代价：不支持下单比价、采销工作台无感知该低价——需在采销侧增加'指定价订单'标记列让采销可查（补偿无感知）。"
>
> 🔗关联因子：MS7↔E8(指定价是比价拦截的另一面)，MS8↔TR9(PLUS传标)+G4(身份互斥)，MS8↔CN(会员发券逆向不作废)

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#多策略类因子（补充：MS7-MS8 积分商城专属）` |

关联卡：
- `FINANCE-RULE-596`
- `FINANCE-RULE-589`
- `FINANCE-RULE-590`
- `FINANCE-RULE-593`
