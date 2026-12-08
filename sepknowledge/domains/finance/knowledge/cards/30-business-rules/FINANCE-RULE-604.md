---
schema_version: 1
id: FINANCE-RULE-604
type: business-rule
title: AUTH5 降级开关 + 灰度
domain: finance
tags:
- AUTH5
- 降级开关
- 灰度鉴权链路故障时是否有开关回退老逻辑
- 按店铺
- 比例灰度
- 灰度期双逻辑并存
- 全量时间点
- finance
summary: 鉴权链路故障时是否有开关回退老逻辑？按店铺/比例灰度？灰度期双逻辑并存？全量时间点？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-AUTH5
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 89
  legacy_end_line: 89
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★
  conclusion: 鉴权链路故障时是否有开关回退老逻辑？按店铺/比例灰度？灰度期双逻辑并存？全量时间点？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# AUTH5 降级开关 + 灰度

## 定义
鉴权链路故障时是否有开关回退老逻辑？按店铺/比例灰度？灰度期双逻辑并存？全量时间点？

## 结构
| AUTH5 | 降级开关 + 灰度 | 鉴权链路故障时是否有开关回退老逻辑？按店铺/比例灰度？灰度期双逻辑并存？全量时间点？ | 鉴权方故障则运营侧全停摆；一刀切全量无法回滚 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★` |
