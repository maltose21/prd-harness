---
schema_version: 1
id: FINANCE-RULE-569
type: business-rule
title: requirements-dimensions-domain ·…
domain: finance
tags:
- requirements-dimensions-domain
- 积分商城域专属兜底维度
- finance
- finance:requirements-dimensions-domain.md#积分商城域专属兜底维度
summary: 积分商城域专属兜底维度
confidence: tentative
source_refs:
- domains/finance/knowledge/requirements-dimensions-domain.md#积分商城域专属兜底维度
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirements-dimensions-domain.md#积分商城域专属兜底维度
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirements-dimensions-domain.md
  legacy_line: 10
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 积分商城域专属兜底维度
  conclusion: 积分商城域专属兜底维度
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions-domain ·…

## 定义
积分商城域专属兜底维度

## 结构
#### 积分商城域专属兜底维度

> 任何积分商城需求分析，除通用维度外，以下域维度也必须有明确答案。

| # | 维度 | 追问形式 | 判断依据 |
|---|------|---------|---------|
| D4 | 商品类型范围 | 涉及哪些商品类型（实物/虚拟/权益/卡券）？ | 积分商城所有需求必问（不同类型路径不同，见 `applications/ware-stock/knowledge/` 27 商品类型） |
| D7 | 架构归属 | 落在 jd-sep（老）/ fin-point-mall（新）/ 两者协作？是否涉及迁移期双写？ | 积分商城双架构必问，影响实现边界（参考 `architecture/capability-map.md`、`architecture/migration-status.md`） |

> 编号 D4/D7 与 common 通用表对齐（通用表跳过这两个编号，由本域表补齐）。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirements-dimensions-domain.md#积分商城域专属兜底维度` |
