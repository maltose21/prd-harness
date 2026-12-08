---
schema_version: 1
id: FINANCE-RULE-554
type: business-rule
title: requirement-type-spines
domain: finance
tags:
- requirement-type-spines
- 需求类型骨架路由
- 积分商城域通用
- 单一真相源
- 本文件定义积分商城域需求的类型分类与对应的构造
- 审查骨架
- 被引用
- 只引用不复制
summary: 需求类型骨架路由（积分商城域通用） 单一真相源 。本文件定义积分商城域需求的类型分类与对应的构造/审查骨架。 被引用（只引用不复制）：sep-prd-writer Rule4、sep-prd-reviewer D7、draft-template
  写法要求、extract-pipeline 类型识别、prd-think…
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 1
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 需求类型骨架路由（积分商城域通用） 单一真相源 。本文件定义积分商城域需求的类型分类与对应的构造/审查骨架。 被引用（只引用不复制）：sep-prd-writer Rule4、sep-prd-reviewer D7、draft-template
    写法要求、extract-pipeline 类型识别、prd-think…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines

## 定义
需求类型骨架路由（积分商城域通用） 单一真相源 。本文件定义积分商城域需求的类型分类与对应的构造/审查骨架。 被引用（只引用不复制）：sep-prd-writer Rule4、sep-prd-reviewer D7、draft-template 写法要求、extract-pipeline 类型识别、prd-think…

## 结构
### 需求类型骨架路由（积分商城域通用）

> **单一真相源**。本文件定义积分商城域需求的类型分类与对应的构造/审查骨架。
> 被引用（只引用不复制）：sep-prd-writer Rule4、sep-prd-reviewer D7、draft-template 写法要求、extract-pipeline 类型识别、prd-thinking-extractor 扫描路由。
>
> **为什么存在**：思维模式框架 M1-M17 移植自卡中台 7 份推卡 PRD，天然偏向"推/不推"决策类需求。但积分商城域有兑换、库存、积分支付等多种需求类型（兑换下单生命周期、退单逆向、兑换提交核销、商品/库存展示）。本文件确保每类需求路由到正确的思维骨架，而非把所有需求都套进决策类视角。
>
> **通用化边界**：本文件覆盖积分商城域内所有需求类型，保留积分商城词汇（商品/SKU/积分/库存/兑换/权益）。不追求跨业务域通用。
>
> **双架构提示**：积分商城为 jd-sep(老)+fin-point-mall(新) 双架构。类型判定与架构归属是**两个正交动作**——判完需求类型后，每个功能点仍需标清落在哪个仓库（见 `domains/finance/knowledge/architecture/capability-map.md`）。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#文件引言` |
