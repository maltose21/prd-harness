---
schema_version: 1
id: MALL-RULE-087
type: business-rule
title: point-shop-sep · business-rules ·…（4）
domain: mall
tags:
- business-rules
- 代码同步2026-11-point-shop-sep
- mall
- point-shop-sep:business-rules#代码同步2026-11-point-shop-sep
summary: '[代码同步2026-11-point-shop-sep] - [point-shop-sep-R019] ScoreOperateParam.expireDate ：积分增减接口入参新增可选过期日期字段，格式为年-月-日（yyyy-MM-dd），发放积分时调用方可借此指定积分过期时间；字段未传时按积分中台默认效期规则…'
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/business-rules.md#代码同步2026-11-point-shop-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep:business-rules#代码同步2026-11-point-shop-sep
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/business-rules.md
  legacy_line: 33
  legacy_end_line: 36
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep
  rule_type: section
  trigger: 代码同步2026-11-point-shop-sep
  conclusion: '[代码同步2026-11-point-shop-sep] - [point-shop-sep-R019] ScoreOperateParam.expireDate ：积分增减接口入参新增可选过期日期字段，格式为年-月-日（yyyy-MM-dd），发放积分时调用方可借此指定积分过期时间；字段未传时按积分中台默认效期规则…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep · business-rules ·…（4）

## 定义
[代码同步2026-11-point-shop-sep] - [point-shop-sep-R019] ScoreOperateParam.expireDate ：积分增减接口入参新增可选过期日期字段，格式为年-月-日（yyyy-MM-dd），发放积分时调用方可借此指定积分过期时间；字段未传时按积分中台默认效期规则…

## 结构
#### [代码同步2026-11-point-shop-sep]

- [point-shop-sep-R019] `ScoreOperateParam.expireDate`：积分增减接口入参新增可选过期日期字段，格式为年-月-日（yyyy-MM-dd），发放积分时调用方可借此指定积分过期时间；字段未传时按积分中台默认效期规则处理，存量调用不受影响(last_verified:2026-11-02)。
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
