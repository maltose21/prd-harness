---
schema_version: 1
id: FINANCE-INT-058
type: integration
title: marketingbeans · capabilities · C…（2）
domain: finance
tags:
- capabilities
- C2. 营销豆过期与提醒
- finance
- marketingbeans:capabilities#C2. 营销豆过期与提醒
summary: C2. 营销豆过期与提醒 - 业务说明：支撑营销豆过期明细、用户过期提醒和普通豆过期查询适配。 - upstream： - 过期提醒/查询调用方 - downstream： - points-expire - 短信/消息通道
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/capabilities.md#C2. 营销豆过期与提醒
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:capabilities#C2. 营销豆过期与提醒
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/capabilities.md
  legacy_line: 19
  legacy_end_line: 28
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: marketingbeans
  upstream: marketingbeans
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · capabilities · C…（2）

## 定义
C2. 营销豆过期与提醒 - 业务说明：支撑营销豆过期明细、用户过期提醒和普通豆过期查询适配。 - upstream： - 过期提醒/查询调用方 - downstream： - points-expire - 短信/消息通道

## 结构
##### C2. 营销豆过期与提醒

- 业务说明：支撑营销豆过期明细、用户过期提醒和普通豆过期查询适配。
- upstream：
- 过期提醒/查询调用方
- downstream：
- points-expire
- 短信/消息通道

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/capabilities.md#C2. 营销豆过期与提醒` |
