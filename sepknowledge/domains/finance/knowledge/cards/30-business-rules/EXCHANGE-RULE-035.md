---
schema_version: 1
id: EXCHANGE-RULE-035
type: business-rule
title: ERP 单用户侧不可取消
domain: exchange
tags:
- 兑换
- ERP
- 订单
- 用户侧不可主动取消
- 只能由系统侧
- exchange
- exchange-business-rules-035
summary: ERP 订单用户侧不可主动取消，只能由系统侧（ERP 订单状态消息）触发取消
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#正常路：兑换取消（Path B 新链路）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-035
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 105
  legacy_end_line: 105
  last_verified_basis: legacy_index_generated_at
  arch: both
  rule_type: rule
  trigger: 正常路：兑换取消（Path B 新链路）
  conclusion: ERP 订单用户侧不可主动取消，只能由系统侧（ERP 订单状态消息）触发取消
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# ERP 单用户侧不可取消

## 定义
ERP 订单用户侧不可主动取消，只能由系统侧（ERP 订单状态消息）触发取消

## 结构
| ERP 单用户侧不可取消 | ERP 订单**用户侧不可主动取消**，只能由系统侧（ERP 订单状态消息）触发取消 | `[arch:both]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#正常路：兑换取消（Path B 新链路）` |
