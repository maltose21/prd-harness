---
schema_version: 1
id: BUSINESSRULES-RULE-006
type: business-rule
title: business-rules · 店铺展示域规则
domain: business-rules
tags:
- 店铺展示域规则
- business-rules
- business-rules:店铺展示域规则
summary: 店铺展示域规则 规则 适用范围 来源 --- ------ --------- ------ S1 入会判断按单卡独立，不做店铺维度聚合 入会判断场景 PM确认 2026-06 S2 "需入会"判断：品牌会员卡类型 或 品牌卡且入会字段有值
  入会判断场景 原始PRD S3 "进行中"活动判断委托激励系统，卡中台不做二…
confidence: tentative
source_refs:
- knowledge/domain/business-rules.md#店铺展示域规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: business-rules:店铺展示域规则
  legacy_type: section
  legacy_path: domain/business-rules.md
  legacy_line: 76
  legacy_end_line: 89
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 店铺展示域规则
  conclusion: 店铺展示域规则 规则 适用范围 来源 --- ------ --------- ------ S1 入会判断按单卡独立，不做店铺维度聚合 入会判断场景 PM确认 2026-06 S2 "需入会"判断：品牌会员卡类型
    或 品牌卡且入会字段有值 入会判断场景 原始PRD S3 "进行中"活动判断委托激励系统，卡中台不做二…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-rules · 店铺展示域规则

## 定义
店铺展示域规则 规则 适用范围 来源 --- ------ --------- ------ S1 入会判断按单卡独立，不做店铺维度聚合 入会判断场景 PM确认 2026-06 S2 "需入会"判断：品牌会员卡类型 或 品牌卡且入会字段有值 入会判断场景 原始PRD S3 "进行中"活动判断委托激励系统，卡中台不做二…

## 结构
#### 店铺展示域规则

| # | 规则 | 适用范围 | 来源 |
|---|------|---------|------|
| S1 | 入会判断按单卡独立，不做店铺维度聚合 | 入会判断场景 | PM确认 2026-06 |
| S2 | "需入会"判断：品牌会员卡类型 或 品牌卡且入会字段有值 | 入会判断场景 | 原始PRD |
| S3 | "进行中"活动判断委托激励系统，卡中台不做二次时间判断 | 活动状态判断 | PM确认 2026-06 |
| S4 | 多卡选优：取赠金/本金比例最高（第一档位），相同取活动ID最大 | 多卡选优场景 | PM确认 2026-06 |
| S5 | 全部档位赠金=0的卡不推荐 | 多卡选优场景 | 原始PRD |
| S6 | 仅统计卡上关联商家ID有信息的卡 | 余额聚合场景 | 原始PRD |
| S7 | 本金数据来自礼品卡系统，赠金+过期时间来自红包系统 | 余额聚合场景 | PM确认 2026-06 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/business-rules.md#店铺展示域规则` |
