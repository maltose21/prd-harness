---
schema_version: 1
id: EXCHANGE-RULE-043
type: business-rule
title: 不可取消
domain: exchange
tags:
- 兑换
- 任何状态都不允许取消
- exchange
- exchange-business-rules-043
summary: 任何状态都不允许取消
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#商品可取消性三类
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-006
fields:
  legacy_id: exchange-business-rules-043
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 135
  legacy_end_line: 135
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 商品可取消性三类
  conclusion: 任何状态都不允许取消
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 不可取消

## 定义
任何状态都不允许取消

## 结构
| 不可取消 | 任何状态都不允许取消 | 内部优惠券、VOP 自营、权益虚拟品卡、京豆、红包等 | R011 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#商品可取消性三类` |

关联卡：
- `FINANCE-RULE-006`
