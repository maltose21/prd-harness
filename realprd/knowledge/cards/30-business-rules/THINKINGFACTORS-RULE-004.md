---
schema_version: 1
id: THINKINGFACTORS-RULE-004
type: business-rule
title: thinking-factors · 配置类因子（补充）
domain: thinking-factors
tags:
- 配置类因子
- 补充
- thinking-factors
- thinking-factors:配置类因子（补充）
summary: 配置类因子（补充） 因子项 精确化追问形式 不确认后果 --- -------- --------------- ----------- P7 路由规则 同一推荐入口按什么维度路由到不同策略（卡种？场景？人群？）？路由条件变更时已进入某策略的用户怎么办？是否需要"先改活动再上线"的前置步骤？
  路由混乱 ✅ P7 好例…
confidence: tentative
source_refs:
- knowledge/domain/thinking-factors.md#配置类因子（补充）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: thinking-factors:配置类因子（补充）
  legacy_type: section
  legacy_path: domain/thinking-factors.md
  legacy_line: 99
  legacy_end_line: 108
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 配置类因子（补充）
  conclusion: 配置类因子（补充） 因子项 精确化追问形式 不确认后果 --- -------- --------------- ----------- P7 路由规则 同一推荐入口按什么维度路由到不同策略（卡种？场景？人群？）？路由条件变更时已进入某策略的用户怎么办？是否需要"先改活动再上线"的前置步骤？
    路由混乱 ✅ P7 好例…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 配置类因子（补充）

## 定义
配置类因子（补充） 因子项 精确化追问形式 不确认后果 --- -------- --------------- ----------- P7 路由规则 同一推荐入口按什么维度路由到不同策略（卡种？场景？人群？）？路由条件变更时已进入某策略的用户怎么办？是否需要"先改活动再上线"的前置步骤？ 路由混乱 ✅ P7 好例…

## 结构
#### 配置类因子（补充）

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| P7 | 路由规则 | 同一推荐入口按什么维度路由到不同策略（卡种？场景？人群？）？路由条件变更时已进入某策略的用户怎么办？是否需要"先改活动再上线"的前置步骤？ | 路由混乱 |

> **✅ P7 好例子**（PRD-06）："活动切换：先改活动再上线" —— 明确了配置变更的操作顺序。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/thinking-factors.md#配置类因子（补充）` |
