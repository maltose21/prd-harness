---
schema_version: 1
id: JOBS-RULE-048
type: business-rule
title: 执行成功后更新成功状态，避免重复处理
domain: jobs
tags:
- 执行成功后更新成功状态
- 避免重复处理
- jobs
- DetailService.updateSyncSucc
- jingbean.dataBack.worker-R005
summary: 执行成功后更新成功状态，避免重复处理
confidence: tentative
source_refs:
- applications/jingbean.dataBack.worker/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean.dataBack.worker-R005
  legacy_type: rule
  legacy_path: applications/jingbean.dataBack.worker/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: DetailService.updateSyncSucc
  source: code
  repo: jingbean.dataBack.worker
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 执行成功后更新成功状态，避免重复处理
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 执行成功后更新成功状态，避免重复处理

## 定义
执行成功后更新成功状态，避免重复处理

## 结构
- [jingbean.dataBack.worker-R005] `DetailService.updateSyncSucc`：执行成功后更新成功状态，避免重复处理(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean.dataBack.worker/system_facts/business-rules.md#业务规则要点` |
