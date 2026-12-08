---
schema_version: 1
id: FINANCE-RULE-108
type: business-rule
title: 退款/取消相关任务通过工作侧接口处理，过期退消息修复需把“权益已过…
domain: finance
tags:
- 退款/取消相关任务通过工作侧接口处理
- 过期退消息修复需把“权益已过期作废失败1004”按可继续退款场景处理
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 退款/取消相关任务通过工作侧接口处理，过期退消息修复需把“权益已过期作废失败1004”按可继续退款场景处理
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次5-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R015
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 31
  legacy_end_line: 31
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanWorkFacadeImpl.refundTaskHandle
  source: TRD-批次5
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次5-jingbean-core
  conclusion: 退款/取消相关任务通过工作侧接口处理，过期退消息修复需把“权益已过期作废失败1004”按可继续退款场景处理
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退款/取消相关任务通过工作侧接口处理，过期退消息修复需把“权益已过…

## 定义
退款/取消相关任务通过工作侧接口处理，过期退消息修复需把“权益已过期作废失败1004”按可继续退款场景处理

## 结构
- [jingbean-core-R015] `JingBeanWorkFacadeImpl.refundTaskHandle`:退款/取消相关任务通过工作侧接口处理，过期退消息修复需把“权益已过期作废失败1004”按可继续退款场景处理(来源:TRD-2026-H1-12-订单退款积分到账延迟,代码已验证JingBeanWorkFacadeImpl.refundTaskHandle,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次5-jingbean-core` |
