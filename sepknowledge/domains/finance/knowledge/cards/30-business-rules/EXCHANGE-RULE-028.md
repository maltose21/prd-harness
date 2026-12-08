---
schema_version: 1
id: EXCHANGE-RULE-028
type: business-rule
title: 扣库存缓存
domain: exchange
tags:
- 兑换
- 库存不足
- 分片锁竞争
- exchange
- exchange-business-rules-028
summary: 库存不足 / 分片锁竞争
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#正常路：兑换提交（Path B 新链路）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-028
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 85
  legacy_end_line: 85
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 正常路：兑换提交（Path B 新链路）
  conclusion: 库存不足 / 分片锁竞争
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 扣库存缓存

## 定义
库存不足 / 分片锁竞争

## 结构
| 扣库存缓存 | 库存不足 / 分片锁竞争 | 回滚已创建兑换单 → 兑换失败（已回滚） | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#正常路：兑换提交（Path B 新链路）` |
