---
schema_version: 1
id: FINANCE-RULE-659
type: business-rule
title: thinking-model-checklist · 元特征检查（…
domain: finance
tags:
- thinking-model-checklist
- 元特征检查（7 条）
- finance
- finance:thinking-model-checklist.md#元特征检查（7 条）
summary: 元特征检查（7 条）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-checklist.md#元特征检查（7 条）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-checklist.md#元特征检查（7 条）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-checklist.md
  legacy_line: 32
  legacy_end_line: 45
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 元特征检查（7 条）
  conclusion: 元特征检查（7 条）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-checklist · 元特征检查（…

## 定义
元特征检查（7 条）

## 结构
#### 元特征检查（7 条）

> 编号用 MF 前缀，避免与异常类因子 E1-E8 混淆。

| # | 检查项 | 元特征 | 达标标准 |
|---|--------|-------|---------|
| MF1 | 不执行条件清单是否穷尽四维度？ | 穷举意识 | 用户/商品/积分/状态都检查过 |
| MF2 | 否决方案是否用删除线保留？ | 决策痕迹 | 排除项有删除线+否决原因 |
| MF3 | 区间/选取是否覆盖全数轴？ | 边界封闭 | 所有分支有终态，无悬空if |
| MF4 | 每个功能点是否自包含？ | 自包含 | 独立可读，差异参数括号标注 |
| MF5 | 策略变更是否新旧完整对照？ | 对照意识 | 现有规则完整复述 |
| MF6 | 计算/分支是否附带数字举例？ | 举例验证 | 正常值+边界值至少各一 |
| MF7 | 输出字段是否逐字段标来源？ | 来源标注 | 每字段标透传/计算来源 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-checklist.md#元特征检查（7 条）` |
