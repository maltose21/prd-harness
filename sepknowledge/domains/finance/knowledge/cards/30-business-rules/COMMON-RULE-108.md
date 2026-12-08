---
schema_version: 1
id: COMMON-RULE-108
type: business-rule
title: thinking-patterns-framework · M3:…
domain: common
tags:
- thinking-patterns-framework
- 'M3: 按实体生命周期拆分'
- common
- 'common:thinking-patterns-framework.md#M3: 按实体生命周期拆分'
summary: 'M3: 按实体生命周期拆分'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M3: 按实体生命周期拆分'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M3: 按实体生命周期拆分'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 74
  legacy_end_line: 85
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M3: 按实体生命周期拆分'
  conclusion: 'M3: 按实体生命周期拆分'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M3:…

## 定义
M3: 按实体生命周期拆分

## 结构
##### M3: 按实体生命周期拆分

**触发**：需求涉及实体的完整历程（兑换下单→展示→使用/履约→回滚）

**PM 应展开**：每阶段调用方和入参出参？"暂无改动"的阶段也要声明。

**颗粒度标准**：每阶段独立成章节，内部按原子操作（查/选/提交/回滚）拆分。

**生成时自问**：这个实体从创建到结束经历几个阶段？每个阶段都覆盖了吗？

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M3: 按实体生命周期拆分` |
