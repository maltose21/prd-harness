---
schema_version: 1
id: COMMON-RULE-112
type: business-rule
title: thinking-patterns-framework · M6:…
domain: common
tags:
- thinking-patterns-framework
- 'M6: 选取四要素'
- common
- 'common:thinking-patterns-framework.md#M6: 选取四要素'
summary: 'M6: 选取四要素'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M6: 选取四要素'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M6: 选取四要素'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 132
  legacy_end_line: 154
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M6: 选取四要素'
  conclusion: 'M6: 选取四要素'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M6:…

## 定义
M6: 选取四要素

## 结构
##### M6: 选取四要素

**触发**：多个候选结果需要选出"最优"（如多个可用权益/优惠选哪个）

**PM 应展开**：
1. **比什么**？（积分价/折扣力度/到手价）
2. **向哪个方向**？（取最大/取最小/取最接近）
3. **并列时怎么办**？（取第一个/优先级兜底）⚠️ **PM 系统性盲区**
4. **无满足条件时怎么办**？（不推/降级到其他策略）

**颗粒度标准**：四要素缺一不可。用数学符号精确表达，并举例。

**生成时自问**：选出来的结果可能并列吗？一个都选不出来时呢？

**两种变体**：

| 变体 | 做法 | 适用场景 |
|------|------|---------|
| 比较选取 | 比什么+方向+兜底 | 从同类候选中选最优 |
| 级联降级 | 优先级排序，逐级尝试（A没有→B→C→不推） | 不同类型的候选 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M6: 选取四要素` |
