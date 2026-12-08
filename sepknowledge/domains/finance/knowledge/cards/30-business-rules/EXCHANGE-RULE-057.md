---
schema_version: 1
id: EXCHANGE-RULE-057
type: business-rule
title: 风控设备信息缺失（B-FIN-05）
domain: exchange
tags:
- 兑换
- 营销风控和
- RCS
- 对设备对象为空显式跳过并告警
- 设备字段不填
- eid
- exchange
- exchange-business-rules-057
summary: 营销风控和 RCS 对设备对象为空显式跳过并告警，设备字段不填；eid 为空也告警；仍按异常放行，不新增拦截
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#2026-12-08 代码事实增量
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-057
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 180
  legacy_end_line: 180
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 2026-12-08 代码事实增量
  conclusion: 营销风控和 RCS 对设备对象为空显式跳过并告警，设备字段不填；eid 为空也告警；仍按异常放行，不新增拦截
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 风控设备信息缺失（B-FIN-05）

## 定义
营销风控和 RCS 对设备对象为空显式跳过并告警，设备字段不填；eid 为空也告警；仍按异常放行，不新增拦截

## 结构
| 风控设备信息缺失（B-FIN-05） | 营销风控和 RCS 对设备对象为空显式跳过并告警，设备字段不填；eid 为空也告警；仍按异常放行，不新增拦截 | `[arch:fin-point-mall]` | [from:代码] fin-point-mall @ `ae9f30000`,`fc374f31b` `RiskControlService.java:81-121,113-155` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#2026-12-08 代码事实增量` |
