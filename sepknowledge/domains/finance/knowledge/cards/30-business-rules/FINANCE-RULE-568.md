---
schema_version: 1
id: FINANCE-RULE-568
type: business-rule
title: requirements-dimensions-domain
domain: finance
tags:
- requirements-dimensions-domain
- 需求分析必确认维度
- 积分商城域专属
- 本文件是
- 的领域补充
- 通用兜底维度
- 文件
- 本文件提供积分商城域专属的兜底维度
summary: 需求分析必确认维度 — 积分商城域专属（domain overlay） 本文件是 common/knowledge/requirements-dimensions.md 的领域补充。 通用兜底维度（D1/D2/D3/D5/D6）在
  common 文件；本文件提供积分商城域专属的兜底维度。 加载时：先读 common…
confidence: tentative
source_refs:
- domains/finance/knowledge/requirements-dimensions-domain.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirements-dimensions-domain.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirements-dimensions-domain.md
  legacy_line: 1
  legacy_end_line: 9
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 需求分析必确认维度 — 积分商城域专属（domain overlay） 本文件是 common/knowledge/requirements-dimensions.md 的领域补充。 通用兜底维度（D1/D2/D3/D5/D6）在
    common 文件；本文件提供积分商城域专属的兜底维度。 加载时：先读 common…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions-domain

## 定义
需求分析必确认维度 — 积分商城域专属（domain overlay） 本文件是 common/knowledge/requirements-dimensions.md 的领域补充。 通用兜底维度（D1/D2/D3/D5/D6）在 common 文件；本文件提供积分商城域专属的兜底维度。 加载时：先读 common…

## 结构
### 需求分析必确认维度 — 积分商城域专属（domain overlay）

> 本文件是 `common/knowledge/requirements-dimensions.md` 的领域补充。
> 通用兜底维度（D1/D2/D3/D5/D6）在 common 文件；本文件提供积分商城域专属的兜底维度。
> 加载时：先读 common 通用表，再合并本表，构成积分商城的完整兜底维度集。
> 来源：移植自卡中台维度规范，按积分商城双架构（jd-sep/fin-point-mall）适配。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirements-dimensions-domain.md#文件引言` |
