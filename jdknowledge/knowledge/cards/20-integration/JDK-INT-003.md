---
schema_version: 1
id: JDK-INT-003
type: integration
title: 京豆活动权限申请与注销管理
domain: finance
tags:
- p2-newadmin-jpos-002
- finance
- integration
- 代码同步
summary: 覆盖活动申请人/风控审批人的申请、续期、注销、注销并转移申请及审批记录查询。
confidence: tentative
source_refs:
- capability-map/p2-capability-inbox.yaml#L531-L531
- capability-map/capability-index.yaml#L38-L38
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  capability_id: p2-newadmin-jpos-002
  operation: add
  confidence: source_backed
  upstream:
  - 运营/业务用户
  downstream:
  - JoySky 申请流程
  - 权限管理表与审批日志
  sink_flag: pending_review
  legacy_id: p2-newadmin-jpos-002
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs: []
gaps:
- 动作
---

# 京豆活动权限申请与注销管理

## 定义
覆盖活动申请人/风控审批人的申请、续期、注销、注销并转移申请及审批记录查询。

## 结构
覆盖活动申请人/风控审批人的申请、续期、注销、注销并转移申请及审批记录查询。

新增“权限申请/续期/注销/豆池转移申请”路由；跨仓实际生效结果加载 newsoa 对应候选。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `capability-map/p2-capability-inbox.yaml#L531-L531` |
