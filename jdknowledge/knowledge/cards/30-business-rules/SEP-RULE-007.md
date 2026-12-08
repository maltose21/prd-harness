---
schema_version: 1
id: SEP-RULE-007
type: business-rule
title: 迁移会由发放明细构造操作流水，字段映射不能缺
domain: sep
tags:
- 迁移会由发放明细构造操作流水
- 字段映射不能缺
- sep
- DBTableMapperConfig.buildTransDetailBySendDetail
- dispatchsvc-R006
summary: 迁移会由发放明细构造操作流水，字段映射不能缺
confidence: tentative
source_refs:
- applications/dispatchsvc/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: dispatchsvc-R006
  legacy_type: rule
  legacy_path: applications/dispatchsvc/system_facts/business-rules.md
  legacy_line: 12
  legacy_end_line: 12
  last_verified_basis: legacy_last_verified
  code_anchor: DBTableMapperConfig.buildTransDetailBySendDetail
  source: code
  repo: dispatchsvc
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 迁移会由发放明细构造操作流水，字段映射不能缺
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 迁移会由发放明细构造操作流水，字段映射不能缺

## 定义
迁移会由发放明细构造操作流水，字段映射不能缺

## 结构
- [dispatchsvc-R006] `DBTableMapperConfig.buildTransDetailBySendDetail`：迁移会由发放明细构造操作流水，字段映射不能缺(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/dispatchsvc/system_facts/business-rules.md#业务规则要点` |
