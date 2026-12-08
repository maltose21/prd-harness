---
schema_version: 1
id: COMMON-RULE-119
type: business-rule
title: thinking-patterns-framework · M12…
domain: common
tags:
- thinking-patterns-framework
- 'M12: 显式声明"不变"'
- common
- 'common:thinking-patterns-framework.md#M12: 显式声明"不变"'
summary: 'M12: 显式声明"不变"'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M12: 显式声明"不变"'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M12: 显式声明"不变"'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 239
  legacy_end_line: 250
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M12: 显式声明"不变"'
  conclusion: 'M12: 显式声明"不变"'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M12…

## 定义
M12: 显式声明"不变"

## 结构
##### M12: 显式声明"不变"

**触发**：新增/改造可能影响已有逻辑

**PM 应展开**：本次改什么？什么不动？不动的原因？

**颗粒度标准**：用"同现有逻辑"/"暂无改动"明确标注。不靠"没提就是不改"暗示。

**生成时自问**：研发看到这个需求会不会问"那XX模块要改吗"？如果会，主动写明"不改"。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M12: 显式声明"不变"` |
