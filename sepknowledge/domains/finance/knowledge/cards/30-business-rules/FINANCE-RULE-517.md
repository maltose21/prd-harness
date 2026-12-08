---
schema_version: 1
id: FINANCE-RULE-517
type: business-rule
title: factor-index · 改单（AMEND,第三种运动,🟢防盲…
domain: finance
tags:
- factor-index
- 改单（AMEND,第三种运动,🟢防盲区储
- finance
- finance:factor-index.md#改单（AMEND,第三种运动,🟢防盲区储备)
summary: 改单（AMEND,第三种运动,🟢防盲区储备)
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#改单（AMEND,第三种运动,🟢防盲区储备)
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#改单（AMEND,第三种运动,🟢防盲区储备)
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 102
  legacy_end_line: 106
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 改单（AMEND,第三种运动,🟢防盲区储备)
  conclusion: 改单（AMEND,第三种运动,🟢防盲区储备)
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 改单（AMEND,第三种运动,🟢防盲…

## 定义
改单（AMEND,第三种运动,🟢防盲区储备)

## 结构
#### 改单（AMEND,第三种运动,🟢防盲区储备)
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| AM1-5 | 可改要素+窗口/改后重校验重计费/跨仓搬迁原子/履约竞态/改单幂等 | 🟢 | 改单(语料无实证) | 域 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#改单（AMEND,第三种运动,🟢防盲区储备)` |
