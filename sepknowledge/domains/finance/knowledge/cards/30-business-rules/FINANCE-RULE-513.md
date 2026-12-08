---
schema_version: 1
id: FINANCE-RULE-513
type: business-rule
title: factor-index · 限购（LIM,fin-point-m…
domain: finance
tags:
- factor-index
- 限购（LIM,fin-point-mal
- finance
- finance:factor-index.md#限购（LIM,fin-point-mall六子域之一)
summary: 限购（LIM,fin-point-mall六子域之一)
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#限购（LIM,fin-point-mall六子域之一)
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#限购（LIM,fin-point-mall六子域之一)
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 59
  legacy_end_line: 68
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 限购（LIM,fin-point-mall六子域之一)
  conclusion: 限购（LIM,fin-point-mall六子域之一)
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 限购（LIM,fin-point-m…

## 定义
限购（LIM,fin-point-mall六子域之一)

## 结构
#### 限购（LIM,fin-point-mall六子域之一)
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| LIM1 限购维度 | pin/商品/活动/日月总限,多维交集 | 🔴 | 消费写/决策 | 域 |
| LIM2 计数累加回滚 | 兑换+1/退单-1,与退分库存归还配对 | 🔴 | 消费写 | 域 |
| LIM3 跨活动共享 | 额度独立vs共享池 | 🟡 | 消费写 | 域 |
| LIM4 与库存预占关系 | 限购校验与库存预占先后+释放 | 🔴 | 消费写 | 域 |
| LIM5 校验时机并发 | 节点选择+并发原子防突破 | 🔴 | 消费写 | 域 |
| LIM6 超限文案降级 | 达限置灰/提示/隐藏,历史超限处理 | 🟡 | 展示 | 域 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#限购（LIM,fin-point-mall六子域之一)` |
