---
schema_version: 1
id: FINANCE-RULE-590
type: business-rule
title: MS8 PLUS会员身份横切叠加（MEMBER-OVERLAY）
domain: finance
tags:
- MS8
- PLUS会员身份横切叠加
- MEMBER
- OVERLAY
- PLUS身份对运费免邮
- 积分翻倍
- 发券是横切叠加而非独立分群
- finance
summary: PLUS身份对运费免邮/积分翻倍/发券是横切叠加而非独立分群？叠加时走权益包结算（不能简单传0/翻倍）？非PLUS与PLUS的同场景行为差异矩阵？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#多策略类因子（补充：MS7-MS8 积分商城专属）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-MS8
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 多策略类因子（补充：MS7-MS8 积分商城专属）
  conclusion: PLUS身份对运费免邮/积分翻倍/发券是横切叠加而非独立分群？叠加时走权益包结算（不能简单传0/翻倍）？非PLUS与PLUS的同场景行为差异矩阵？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# MS8 PLUS会员身份横切叠加（MEMBER-OVERLAY）

## 定义
PLUS身份对运费免邮/积分翻倍/发券是横切叠加而非独立分群？叠加时走权益包结算（不能简单传0/翻倍）？非PLUS与PLUS的同场景行为差异矩阵？

## 结构
| MS8 | PLUS会员身份横切叠加（MEMBER-OVERLAY）| PLUS身份对运费免邮/积分翻倍/发券是横切叠加而非独立分群？叠加时走权益包结算（不能简单传0/翻倍）？非PLUS与PLUS的同场景行为差异矩阵？ | 会员权益与普通逻辑混算、成本记错主体 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#多策略类因子（补充：MS7-MS8 积分商城专属）` |
