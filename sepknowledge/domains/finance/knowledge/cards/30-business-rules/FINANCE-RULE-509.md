---
schema_version: 1
id: FINANCE-RULE-509
type: business-rule
title: factor-index · 决策类相关
domain: finance
tags:
- factor-index
- 决策类相关
- finance
- finance:factor-index.md#决策类相关
summary: 决策类相关
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#决策类相关
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#决策类相关
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 8
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 决策类相关
  conclusion: 决策类相关
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 决策类相关

## 定义
决策类相关

## 结构
#### 决策类相关
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| M4 反向穷举 | 先写"不做条件"按维度穷举 | 🟡 | 决策 | 框架 |
| M6 选取四要素 | 比什么/方向/并列/无匹配 | 🟡 | 决策 | 框架 |
| M7 条件分支树 | 分支穷尽+边界闭合+显式else | 🟡 | 决策 | 框架 |
| M5 数值精确 | 公式+取整+举例 | 🟡 | 决策(计算) | 框架 |
| F1 屏蔽过滤 | 屏蔽条件清单+粒度+降级 | 🟡 | 决策 | 通用 |
| C1-C7 计算 | 取整/顺序/精度/零值/最小值/边界 | 🟡 | 决策(计算) | 通用 |
| S1-S5 选取 | 比较字段/方向/并列/无匹配/变体 | 🟡 | 决策 | 通用 |
| G1-G5 分群 | 定义/判定系统/退出后身份/互斥/边界case | 🟡 | 决策 | 通用 |
| MS1-MS8 多策略 | 互斥共存/优先级/切换/AB/碰撞/操作枚举/指定价绕过(MS7)/会员叠加(MS8) | 🟡 | 决策 | 通用+域 |
| CROSS1/VT1 跨调用 | 多阶段一致性/实体类型分叉 | 🟡 | 决策 | 通用 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#决策类相关` |
