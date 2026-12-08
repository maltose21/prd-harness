---
schema_version: 1
id: COMMON-RULE-038
type: business-rule
title: prd-process-rules · 三、模块聚焦
domain: common
tags:
- prd-process-rules
- 三、模块聚焦
- common
- common:prd-process-rules.md#三、模块聚焦
summary: 三、模块聚焦
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#三、模块聚焦
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#三、模块聚焦
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 78
  legacy_end_line: 89
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三、模块聚焦
  conclusion: 三、模块聚焦
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 三、模块聚焦

## 定义
三、模块聚焦

## 结构
#### 三、模块聚焦

主 PRD 涉及多系统时：
1. Phase 0 必须先识别用户负责哪个模块；材料无法判断时才询问
2. 只提取和追问该模块相关的需求项
3. 其他模块作为上下游依赖标注（入参/出参），不展开分析

> 域内模块清单与跨架构聚焦规则（具体模块名、跨仓库调用、迁移状态判断）见
> `domains/finance/knowledge/prd-process-rules-domain.md`。本通用文件只定义"聚焦单一负责模块"的方法，不绑定具体模块名。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#三、模块聚焦` |
