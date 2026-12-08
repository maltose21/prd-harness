---
schema_version: 1
id: COMMON-RULE-071
type: business-rule
title: prd-standard · Reviewer 维度与质量标准映射
domain: common
tags:
- prd-standard
- Reviewer 维度与质量标准映射
- common
- common:prd-standard.md#Reviewer 维度与质量标准映射
summary: Reviewer 维度与质量标准映射
confidence: tentative
source_refs:
- common/knowledge/prd-standard.md#Reviewer 维度与质量标准映射
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-standard.md#Reviewer 维度与质量标准映射
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 199
  legacy_end_line: 212
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: Reviewer 维度与质量标准映射
  conclusion: Reviewer 维度与质量标准映射
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · Reviewer 维度与质量标准映射

## 定义
Reviewer 维度与质量标准映射

## 结构
#### Reviewer 维度与质量标准映射

| Reviewer 维度 | 对应质量标准项 | 阻塞层级 |
|--------------|--------------|---------|
| D1 规则准确性 | L1-1 | L1 |
| D2 追问必要性 | L1-2 | L1 |
| D3 方案可行性 | L1-3, L1-4 | L1 (L1-4不可降级) |
| D4 自洽性 | L2-1 | L2 |
| D5 遗漏检测 | L2-2, L2-3, L2-4 | L2 |
| D6 语言合规 | L0-3 | L0 |
| D7 思维完整性 | L0-2(类型子字段), L1-6(结构化输出) | 按类型动态：核心动作模式缺失=L1阻塞 |
| §3A 交互规格 | L1-7(字段级颗粒度) | 涉交互=L1；纯后端 n/a |
| 下游可开工度 | L1-8(不甩产研/不矛盾/推断收敛/交代衔接) | L1；矛盾类不可降级 |
| D9 draft字段级/可开工度 | L1-7, L1-8 | draft 阶段前移检查；字段级不足/纯后端替代缺失/甩产研/推断未收敛=L1，矛盾类不可降级 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#Reviewer 维度与质量标准映射` |
