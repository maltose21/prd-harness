---
schema_version: 1
id: COMMON-INT-005
type: integration
title: thinking-patterns-framework · M2:…
domain: common
tags:
- thinking-patterns-framework
- 'M2: 按调用时序拆分'
- common
- 'common:thinking-patterns-framework.md#M2: 按调用时序拆分'
summary: 'M2: 按调用时序拆分'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M2: 按调用时序拆分'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M2: 按调用时序拆分'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 62
  legacy_end_line: 73
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M2:…

## 定义
M2: 按调用时序拆分

## 结构
##### M2: 按调用时序拆分

**触发**：同一功能在不同调用阶段信息完整度不同

**PM 应展开**：每阶段能传什么？拿不到的对应跳过什么？结果如何衔接？

**颗粒度标准**：每次调用独立描述入参、校验规则、返回值。"此阶段不适用"的规则用删除线标注而非省略。

**生成时自问**：调用方会分多次调用吗？每次能传什么、不能传什么？

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M2: 按调用时序拆分` |
