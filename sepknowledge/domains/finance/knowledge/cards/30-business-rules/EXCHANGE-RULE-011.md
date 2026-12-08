---
schema_version: 1
id: EXCHANGE-RULE-011
type: business-rule
title: 取消可行性
domain: exchange
tags:
- 兑换
- 不同商品类型的可取消性不同
- 见
- 商品可取消性三类
- exchange
- exchange-business-rules-011
summary: 不同商品类型的可取消性不同（见「商品可取消性三类」）
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-005
- FINANCE-RULE-007
fields:
  legacy_id: exchange-business-rules-011
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 33
  legacy_end_line: 33
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 业务规则
  conclusion: 不同商品类型的可取消性不同（见「商品可取消性三类」）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 取消可行性

## 定义
不同商品类型的可取消性不同（见「商品可取消性三类」）

## 结构
| 取消可行性 | 不同商品类型的可取消性不同（见「商品可取消性三类」） | `[arch:fin-point-mall]` | R010-R012 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#业务规则` |

关联卡：
- `FINANCE-RULE-005`
- `FINANCE-RULE-007`
