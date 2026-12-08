---
schema_version: 1
id: WARESTOCK-RULE-036
type: business-rule
title: 库存分片不一致
domain: ware-stock
tags:
- 商品库存
- 合并扣减时检测溢出
- ware-stock
- ware-stock-business-rules-036
summary: 合并扣减时检测溢出
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#库存同步（跨系统，单向只读）`[arch:both]`
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-business-rules-036
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 79
  legacy_end_line: 79
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存同步（跨系统，单向只读）`[arch:both]`
  conclusion: 合并扣减时检测溢出
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 库存分片不一致

## 定义
合并扣减时检测溢出

## 结构
| 库存分片不一致 | 合并扣减时检测溢出 [AI推断，待研发确认] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#库存同步（跨系统，单向只读）`[arch:both]`` |
