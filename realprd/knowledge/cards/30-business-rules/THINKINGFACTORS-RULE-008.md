---
schema_version: 1
id: THINKINGFACTORS-RULE-008
type: business-rule
title: thinking-factors · 多策略类因子（补充）
domain: thinking-factors
tags:
- 多策略类因子
- 补充
- thinking-factors
- thinking-factors:多策略类因子（补充）
summary: 多策略类因子（补充） 因子项 精确化追问形式 不确认后果 --- -------- --------------- ----------- MS6 活动类型×操作枚举 新增卡种/活动类型需支持哪些操作（查/勾/用/回滚）？不支持的操作返回什么错误？现有操作是否都能兼容新类型？
  新活动类型上线后部分操作报错 ✅ MS6…
confidence: tentative
source_refs:
- knowledge/domain/thinking-factors.md#多策略类因子（补充）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: thinking-factors:多策略类因子（补充）
  legacy_type: section
  legacy_path: domain/thinking-factors.md
  legacy_line: 185
  legacy_end_line: 194
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 多策略类因子（补充）
  conclusion: 多策略类因子（补充） 因子项 精确化追问形式 不确认后果 --- -------- --------------- ----------- MS6 活动类型×操作枚举 新增卡种/活动类型需支持哪些操作（查/勾/用/回滚）？不支持的操作返回什么错误？现有操作是否都能兼容新类型？
    新活动类型上线后部分操作报错 ✅ MS6…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 多策略类因子（补充）

## 定义
多策略类因子（补充） 因子项 精确化追问形式 不确认后果 --- -------- --------------- ----------- MS6 活动类型×操作枚举 新增卡种/活动类型需支持哪些操作（查/勾/用/回滚）？不支持的操作返回什么错误？现有操作是否都能兼容新类型？ 新活动类型上线后部分操作报错 ✅ MS6…

## 结构
#### 多策略类因子（补充）

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| MS6 | 活动类型×操作枚举 | 新增卡种/活动类型需支持哪些操作（查/勾/用/回滚）？不支持的操作返回什么错误？现有操作是否都能兼容新类型？ | 新活动类型上线后部分操作报错 |

> **✅ MS6 好例子**（PRD-05）："统一在各接口增加对健康品牌卡的支持" + "查/勾/用/回滚" 四个操作逐一说明 —— 操作枚举完整。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/thinking-factors.md#多策略类因子（补充）` |
