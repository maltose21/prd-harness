---
schema_version: 1
id: SEP-RULE-014
type: business-rule
title: B-FIN-05 营销风控和 RCS 显式跳过并告警，设备字段不填…
domain: finance
tags:
- B-FIN-05
- fin-point-mall
- business-rule
- 代码同步
- finance
summary: 营销风控和 RCS 显式跳过并告警，设备字段不填；eid 为空也告警，仍是放行而非新增拦截。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/fin-point-mall.md#L341-L341
- applications/exchange/knowledge/business-rules.md#L180-L180
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-FIN-05
  repo: fin-point-mall
  commit:
  - ae9f30000
  - fc374f31b
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 营销风控和 RCS 显式跳过并告警，设备字段不填；eid 为空也告警，仍是放行而非新增拦截。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-FIN-05
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- fin-point-mall/fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/rights/service/impl/RiskControlService.java:81-121
- fin-point-mall/fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/rights/service/impl/RiskControlService.java:113-155
gaps:
- 动作
---

# B-FIN-05 营销风控和 RCS 显式跳过并告警，设备字段不填…

## 定义
营销风控和 RCS 显式跳过并告警，设备字段不填；eid 为空也告警，仍是放行而非新增拦截。

## 结构
营销风控和 RCS 显式跳过并告警，设备字段不填；eid 为空也告警，仍是放行而非新增拦截。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md#L341-L341` |
