---
schema_version: 1
id: SEP-RULE-049
type: business-rule
title: 兑换设备信息透传新增IP字段与eid并列
domain: sep
tags:
- 兑换设备信息透传新增IP字段与eid并列
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 兑换提交时设备信息在原有eid基础上新增IP字段一并透传给soa，设备风控/埋点类需求涉及设备信息需同时覆盖eid与IP两个字段
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R032
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 51
  legacy_end_line: 51
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeController.submitExchangeOrder
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 兑换提交时设备信息在原有eid基础上新增IP字段一并透传给soa，设备风控/埋点类需求涉及设备信息需同时覆盖eid与IP两个字段
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换设备信息透传新增IP字段与eid并列

## 定义
兑换提交时设备信息在原有eid基础上新增IP字段一并透传给soa，设备风控/埋点类需求涉及设备信息需同时覆盖eid与IP两个字段

## 结构
- [jd-sep-R032] `ExchangeController.submitExchangeOrder`：兑换提交时设备信息在原有eid基础上新增IP字段一并透传给soa，设备风控/埋点类需求涉及设备信息需同时覆盖eid与IP两个字段(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
