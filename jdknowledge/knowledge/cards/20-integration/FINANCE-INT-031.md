---
schema_version: 1
id: FINANCE-INT-031
type: integration
title: jingbean-binlake · capabilities ·…（3）
domain: finance
tags:
- capabilities
- C2. 交易回滚消息处理
- finance
- jingbean-binlake:capabilities#C2. 交易回滚消息处理
summary: C2. 交易回滚消息处理 - 业务说明：消费京豆交易回滚消息并做幂等、成功/失败状态识别。 - upstream： - 交易回滚消息生产方 - downstream： - 用户可见流水/交易请求转换
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/capabilities.md#C2. 交易回滚消息处理
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jingbean-binlake:capabilities#C2. 交易回滚消息处理
  legacy_type: section
  legacy_path: applications/jingbean-binlake/system_facts/capabilities.md
  legacy_line: 16
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-binlake
  upstream: jingbean-binlake
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jingbean-binlake · capabilities ·…（3）

## 定义
C2. 交易回滚消息处理 - 业务说明：消费京豆交易回滚消息并做幂等、成功/失败状态识别。 - upstream： - 交易回滚消息生产方 - downstream： - 用户可见流水/交易请求转换

## 结构
##### C2. 交易回滚消息处理

- 业务说明：消费京豆交易回滚消息并做幂等、成功/失败状态识别。
- upstream：
- 交易回滚消息生产方
- downstream：
- 用户可见流水/交易请求转换

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/capabilities.md#C2. 交易回滚消息处理` |
