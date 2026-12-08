---
schema_version: 1
id: JDK-INT-005
type: integration
title: 豆池延期申请与审批落地
domain: finance
tags:
- p2-newadmin-jpos-003
- finance
- integration
- 代码同步
summary: 发起豆池延期 JoySky 申请，通过后同步财务账户与活动/规则结束时间。
confidence: tentative
source_refs:
- capability-map/p2-capability-inbox.yaml#L577-L577
- capability-map/capability-index.yaml#L56-L56
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  capability_id: p2-newadmin-jpos-003
  operation: add
  confidence: source_backed
  upstream:
  - 运营申请人
  - JoySky 审批结果 MQ
  downstream:
  - ERP 业务账户
  - 活动与活动规则
  sink_flag: pending_review
  legacy_id: p2-newadmin-jpos-003
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 动作
---

# 豆池延期申请与审批落地

## 定义
发起豆池延期 JoySky 申请，通过后同步财务账户与活动/规则结束时间。

## 结构
发起豆池延期 JoySky 申请，通过后同步财务账户与活动/规则结束时间。

新增“豆池延期/活动延期”路由；jingbean_erp 仅按 newsoa 对其导出服务的直接调用作证，不推其他写路径。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `capability-map/p2-capability-inbox.yaml#L577-L577` |
