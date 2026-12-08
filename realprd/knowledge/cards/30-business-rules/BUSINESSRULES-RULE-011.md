---
schema_version: 1
id: BUSINESSRULES-RULE-011
type: business-rule
title: business-rules · 结算域规则（补充）
domain: business-rules
tags:
- 结算域规则
- 补充
- business-rules
- business-rules:结算域规则（补充）
summary: 结算域规则（补充） 规则 适用范围 来源 --- ------ --------- ------ T4 存在两套接口并存（混合/非混合），新需求默认走混合结算 结算页 core/settlement.md T5 下单前有独立校验步骤，不可跳过直接下单
  结算使用 core/settlement.md ---
confidence: tentative
source_refs:
- knowledge/domain/business-rules.md#结算域规则（补充）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: business-rules:结算域规则（补充）
  legacy_type: section
  legacy_path: domain/business-rules.md
  legacy_line: 132
  legacy_end_line: 140
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 结算域规则（补充）
  conclusion: 结算域规则（补充） 规则 适用范围 来源 --- ------ --------- ------ T4 存在两套接口并存（混合/非混合），新需求默认走混合结算 结算页 core/settlement.md T5 下单前有独立校验步骤，不可跳过直接下单
    结算使用 core/settlement.md ---
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-rules · 结算域规则（补充）

## 定义
结算域规则（补充） 规则 适用范围 来源 --- ------ --------- ------ T4 存在两套接口并存（混合/非混合），新需求默认走混合结算 结算页 core/settlement.md T5 下单前有独立校验步骤，不可跳过直接下单 结算使用 core/settlement.md ---

## 结构
#### 结算域规则（补充）

| # | 规则 | 适用范围 | 来源 |
|---|------|---------|------|
| T4 | 存在两套接口并存（混合/非混合），新需求默认走混合结算 | 结算页 | core/settlement.md |
| T5 | 下单前有独立校验步骤，不可跳过直接下单 | 结算使用 | core/settlement.md |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/business-rules.md#结算域规则（补充）` |
