---
schema_version: 1
id: FINANCE-RULE-537
type: business-rule
title: prd-process-rules-domain
domain: finance
tags:
- prd-process-rules-domain
- 过程规则
- 积分商城域专属补充
- 本文件是
- 的领域补充
- 通用文件定义
- 追问路由分类
- 模块聚焦方法
summary: PRD 过程规则 — 积分商城域专属补充（domain overlay） 本文件是 common/knowledge/prd-process-rules.md 的领域补充。 通用文件定义"追问路由分类、模块聚焦方法、待产研讨论格式"等跨域方法；
  本文件提供积分商城双架构（jd-sep 老 / fin-point-ma…
confidence: tentative
source_refs:
- domains/finance/knowledge/prd-process-rules-domain.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:prd-process-rules-domain.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/prd-process-rules-domain.md
  legacy_line: 1
  legacy_end_line: 9
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: PRD 过程规则 — 积分商城域专属补充（domain overlay） 本文件是 common/knowledge/prd-process-rules.md 的领域补充。 通用文件定义"追问路由分类、模块聚焦方法、待产研讨论格式"等跨域方法；
    本文件提供积分商城双架构（jd-sep 老 / fin-point-ma…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules-domain

## 定义
PRD 过程规则 — 积分商城域专属补充（domain overlay） 本文件是 common/knowledge/prd-process-rules.md 的领域补充。 通用文件定义"追问路由分类、模块聚焦方法、待产研讨论格式"等跨域方法； 本文件提供积分商城双架构（jd-sep 老 / fin-point-ma…

## 结构
### PRD 过程规则 — 积分商城域专属补充（domain overlay）

> 本文件是 `common/knowledge/prd-process-rules.md` 的领域补充。
> 通用文件定义"追问路由分类、模块聚焦方法、待产研讨论格式"等跨域方法；
> 本文件提供积分商城双架构（jd-sep 老 / fin-point-mall 新）下的域专属判定规则。
> 加载时：通用文件 + 本域文件合并使用。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/prd-process-rules-domain.md#文件引言` |
