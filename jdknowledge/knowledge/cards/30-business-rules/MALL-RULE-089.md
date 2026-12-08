---
schema_version: 1
id: MALL-RULE-089
type: business-rule
title: 过期日期仅积分中台链路非空时透传，回滚与其他供应商不支持
domain: mall
tags:
- 过期日期仅积分中台链路非空时透传
- 回滚与其他供应商不支持
- 积分商城
- 兑换
- 通兑
- 库存
- 兑鸥
- 藏经阁
summary: 过期日期仅对积分中台（京豆）增减链路生效，积分中台供应商链路与积分中台渠道链路都只在调用方传了日期时才透传给积分中台；积分回滚不支持指定过期日期，CRM/JSF/HTTP/万家等其他积分供应商也未接入该字段，PRD 涉及这些渠道时不得承诺可指定过期时间
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/business-rules.md#代码同步2026-11-point-shop-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep-R020
  legacy_type: rule
  legacy_path: applications/point-shop-sep/system_facts/business-rules.md
  legacy_line: 36
  legacy_end_line: 36
  last_verified_basis: legacy_last_verified
  code_anchor: PointsScoreSupplier.buildOperateJPeasRequest
  source: code
  repo: point-shop-sep
  rule_type: rule
  trigger: 代码同步2026-11-point-shop-sep
  conclusion: 过期日期仅对积分中台（京豆）增减链路生效，积分中台供应商链路与积分中台渠道链路都只在调用方传了日期时才透传给积分中台；积分回滚不支持指定过期日期，CRM/JSF/HTTP/万家等其他积分供应商也未接入该字段，PRD
    涉及这些渠道时不得承诺可指定过期时间
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 过期日期仅积分中台链路非空时透传，回滚与其他供应商不支持

## 定义
过期日期仅对积分中台（京豆）增减链路生效，积分中台供应商链路与积分中台渠道链路都只在调用方传了日期时才透传给积分中台；积分回滚不支持指定过期日期，CRM/JSF/HTTP/万家等其他积分供应商也未接入该字段，PRD 涉及这些渠道时不得承诺可指定过期时间

## 结构
- [point-shop-sep-R020] `PointsScoreSupplier.buildOperateJPeasRequest`：过期日期仅对积分中台（京豆）增减链路生效，积分中台供应商链路与积分中台渠道链路都只在调用方传了日期时才透传给积分中台；积分回滚不支持指定过期日期，CRM/JSF/HTTP/万家等其他积分供应商也未接入该字段，PRD 涉及这些渠道时不得承诺可指定过期时间(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/business-rules.md#代码同步2026-11-point-shop-sep` |
