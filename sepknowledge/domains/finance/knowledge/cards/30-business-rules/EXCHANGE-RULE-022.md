---
schema_version: 1
id: EXCHANGE-RULE-022
type: business-rule
title: 发放结果不确定 ⇒ 重试发放而非取消
domain: exchange
tags:
- 兑换
- 发放结果不确定
- 超时
- 宕机
- 时
- 优先
- exchange
- exchange-business-rules-022
summary: 发放结果不确定（超时/宕机）时，优先重试发放而非直接回滚；重试成功标记无需补偿，重试用尽仍失败才标记需补偿且当前环节不回退
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#关键不变式：权益发放成功后，兑换强制成功、不回滚
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-022
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 51
  legacy_end_line: 51
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 关键不变式：权益发放成功后，兑换强制成功、不回滚
  conclusion: 发放结果不确定（超时/宕机）时，优先重试发放而非直接回滚；重试成功标记无需补偿，重试用尽仍失败才标记需补偿且当前环节不回退
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 发放结果不确定 ⇒ 重试发放而非取消

## 定义
发放结果不确定（超时/宕机）时，优先重试发放而非直接回滚；重试成功标记无需补偿，重试用尽仍失败才标记需补偿且当前环节不回退

## 结构
| 发放结果不确定 ⇒ 重试发放而非取消 | 发放结果不确定（超时/宕机）时，优先**重试发放**而非直接回滚；重试成功标记无需补偿，重试用尽仍失败才标记需补偿且当前环节不回退 | `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#关键不变式：权益发放成功后，兑换强制成功、不回滚` |
