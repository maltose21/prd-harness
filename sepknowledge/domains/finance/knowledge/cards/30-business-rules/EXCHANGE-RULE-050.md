---
schema_version: 1
id: EXCHANGE-RULE-050
type: business-rule
title: 爱康国宾体检权益（外部先发、本系统仅登记，发放直接返回成功）
domain: exchange
tags:
- 兑换
- HEALTH
- CHECK
- 类型码
- '27'
- exchange
- exchange-business-rules-050
summary: HEALTH CHECK / 类型码 27
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#权益处理器清单（9 种，按商品类型路由）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-050
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 151
  legacy_end_line: 151
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 权益处理器清单（9 种，按商品类型路由）
  conclusion: HEALTH CHECK / 类型码 27
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 爱康国宾体检权益（外部先发、本系统仅登记，发放直接返回成功）

## 定义
HEALTH CHECK / 类型码 27

## 结构
| 爱康国宾体检权益（外部先发、本系统仅登记，发放直接返回成功）| HEALTH_CHECK / 类型码 27 | 仅成功后可取消 | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#权益处理器清单（9 种，按商品类型路由）` |
