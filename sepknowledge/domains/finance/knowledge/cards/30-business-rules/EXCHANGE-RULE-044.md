---
schema_version: 1
id: EXCHANGE-RULE-044
type: business-rule
title: 仅成功后可取消
domain: exchange
tags:
- 兑换
- 不支持常规取消
- 但兑换成功后可经
- 权益可取消前检查
- 由第三方决定是否放行
- exchange
- exchange-business-rules-044
summary: 不支持常规取消，但兑换成功后可经「权益可取消前检查」由第三方决定是否放行
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#商品可取消性三类
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-007
fields:
  legacy_id: exchange-business-rules-044
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 136
  legacy_end_line: 136
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 商品可取消性三类
  conclusion: 不支持常规取消，但兑换成功后可经「权益可取消前检查」由第三方决定是否放行
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 仅成功后可取消

## 定义
不支持常规取消，但兑换成功后可经「权益可取消前检查」由第三方决定是否放行

## 结构
| 仅成功后可取消 | 不支持常规取消，但兑换成功后可经「权益可取消前检查」由第三方决定是否放行 | 京东寄件、京东健康问诊、京东读书、体检、科技券/白条券、PLUS 异业、PLUS 券包 | R012 |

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
- `FINANCE-RULE-007`
