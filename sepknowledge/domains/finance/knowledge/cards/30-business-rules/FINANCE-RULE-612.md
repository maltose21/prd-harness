---
schema_version: 1
id: FINANCE-RULE-612
type: business-rule
title: CN7 退积分 vs 返限购资格解耦（效期断开）
domain: finance
tags:
- CN7
- 退积分
- vs
- 返限购资格解耦
- 效期断开
- 退分时是否同时返还限购资格
- 效期连续
- finance
summary: 退分时是否同时返还限购资格？"效期连续→退分""效期断开→不退分但返限购资格"这种非对称是否成立？两者是一个开关还是两条独立决策？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#消费/核销类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-CN7
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 109
  legacy_end_line: 109
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 消费/核销类因子
  conclusion: 退分时是否同时返还限购资格？"效期连续→退分""效期断开→不退分但返限购资格"这种非对称是否成立？两者是一个开关还是两条独立决策？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# CN7 退积分 vs 返限购资格解耦（效期断开）

## 定义
退分时是否同时返还限购资格？"效期连续→退分""效期断开→不退分但返限购资格"这种非对称是否成立？两者是一个开关还是两条独立决策？

## 结构
| CN7 | 退积分 vs 返限购资格解耦（效期断开）| 退分时是否同时返还限购资格？"效期连续→退分""效期断开→不退分但返限购资格"这种非对称是否成立？两者是一个开关还是两条独立决策？ | 退分与限购耦合，效期断开场景错退/错返 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#消费/核销类因子` |
