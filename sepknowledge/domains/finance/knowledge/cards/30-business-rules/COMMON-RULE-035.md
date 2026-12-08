---
schema_version: 1
id: COMMON-RULE-035
type: business-rule
title: prd-process-rules · 加载规则
domain: common
tags:
- prd-process-rules
- 加载规则
- common
- common:prd-process-rules.md#加载规则
summary: 加载规则
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#加载规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#加载规则
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 54
  legacy_end_line: 64
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 加载规则
  conclusion: 加载规则
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 加载规则

## 定义
加载规则

## 结构
##### 加载规则

- `domains/finance/knowledge/system-overview.md`：每次 PRD 分析必须加载
- 模块详情：根据需求涉及的模块按需加载（PM 声明或从需求描述中识别）
  - 兑换模块：`applications/exchange/knowledge/`
  - 商品库存模块：`applications/ware-stock/knowledge/`
  - 积分支付模块：`applications/point-pay/knowledge/`
- Constitution：Phase 2 自动加载，其中规则直接应用不追问
- 架构认知：涉及系统边界问题时加载 `domains/finance/knowledge/architecture/` 目录
- 知识库"待定事项" = 已知未决，遇到时标记而非推断

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#加载规则` |
