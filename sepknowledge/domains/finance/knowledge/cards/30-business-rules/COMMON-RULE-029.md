---
schema_version: 1
id: COMMON-RULE-029
type: business-rule
title: prd-process-rules · 三方路由详述
domain: common
tags:
- prd-process-rules
- 三方路由详述
- common
- common:prd-process-rules.md#三方路由详述
summary: 三方路由详述
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#三方路由详述
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#三方路由详述
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 9
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三方路由详述
  conclusion: 三方路由详述
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 三方路由详述

## 定义
三方路由详述

## 结构
##### 三方路由详述

| 路由 | 标记 | 处理方式 | 典型场景 |
|------|------|---------|---------|
| 产品 | `[产品]` | 全流程只选 1 个最关键问题当场追问；其余先自决并列代拍决策 | 功能范围、优先级、纯主观边界、错了会大返工的取舍 |
| 业务 | `[业务]` | 标记待确认，收集到输出文档，不阻塞 | 业务规则定义、合规条款、流程归属 |
| 研发 | `[研发]` | 标记待确认，收集到输出文档，不阻塞 | 性能可行性、架构约束、实现成本 |
| 产研 | `🔧 待产研讨论` | 技术约束反向影响产品方案时抛出 | 循环调用风险、高耦合模块、QPS 瓶颈 |
| 架构 | `🏗️ 架构决策` | 涉及多系统/新老架构职责划分时抛出 | 跨系统能力归属、迁移期双写策略、跨仓库数据一致性 |

> **多架构域补充规则**：当域内存在新老架构并行（如积分商城 jd-sep/fin-point-mall）时，架构路由的域专属判定规则见
> `domains/finance/knowledge/prd-process-rules-domain.md`。本通用文件只定义路由分类，不绑定具体系统名。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#三方路由详述` |
