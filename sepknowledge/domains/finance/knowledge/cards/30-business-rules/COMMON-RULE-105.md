---
schema_version: 1
id: COMMON-RULE-105
type: business-rule
title: thinking-patterns-framework · 零、使…
domain: common
tags:
- thinking-patterns-framework
- 零、使用流水线（写 PRD 时的推荐执行
- common
- common:thinking-patterns-framework.md#零、使用流水线（写 PRD 时的推荐执行顺序）
summary: 零、使用流水线（写 PRD 时的推荐执行顺序）
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#零、使用流水线（写 PRD 时的推荐执行顺序）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#零、使用流水线（写 PRD 时的推荐执行顺序）
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 9
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 零、使用流水线（写 PRD 时的推荐执行顺序）
  conclusion: 零、使用流水线（写 PRD 时的推荐执行顺序）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 零、使…

## 定义
零、使用流水线（写 PRD 时的推荐执行顺序）

## 结构
#### 零、使用流水线（写 PRD 时的推荐执行顺序）

```
Step 0: 定边界 → M13(不做什么) + M12(不变什么)
Step 1: 定骨架 → M3(生命周期) → M1(场景分治) → M2(时序拆分)
Step 2: 填规则 → M4(反向穷举) → M4a(反直觉例外) → M7(条件分支树)
Step 3: 精量化 → M5(数值精确) → M6(选取四要素)
Step 4: 标变更 → M8(新旧对照) → M16(复用声明)
Step 5: 标协同 → M9(职责归属) → M10(透传vs加工) → M11(依赖)  ← 三件套检查链
Step 6: 标不确定 → M14(待确认) → M15(切量实验)
Step 7: 标失败 → M17(失败原因分类)
```

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#零、使用流水线（写 PRD 时的推荐执行顺序）` |
