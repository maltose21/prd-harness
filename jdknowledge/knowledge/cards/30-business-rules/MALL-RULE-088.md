---
schema_version: 1
id: MALL-RULE-088
type: business-rule
title: 积分增减入参新增可选过期日期字段（yyyy-MM-dd），未传走中…
domain: mall
tags:
- 积分增减入参新增可选过期日期字段（yyyy-MM-dd）
- 未传走中台默认效期
- 积分商城
- 兑换
- 通兑
- 库存
- 兑鸥
- 藏经阁
summary: 积分增减接口入参新增可选过期日期字段，格式为年-月-日（yyyy-MM-dd），发放积分时调用方可借此指定积分过期时间；字段未传时按积分中台默认效期规则处理，存量调用不受影响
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
  legacy_id: point-shop-sep-R019
  legacy_type: rule
  legacy_path: applications/point-shop-sep/system_facts/business-rules.md
  legacy_line: 35
  legacy_end_line: 35
  last_verified_basis: legacy_last_verified
  code_anchor: ScoreOperateParam.expireDate
  source: code
  repo: point-shop-sep
  rule_type: rule
  trigger: 代码同步2026-11-point-shop-sep
  conclusion: 积分增减接口入参新增可选过期日期字段，格式为年-月-日（yyyy-MM-dd），发放积分时调用方可借此指定积分过期时间；字段未传时按积分中台默认效期规则处理，存量调用不受影响
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分增减入参新增可选过期日期字段（yyyy-MM-dd），未传走中…

## 定义
积分增减接口入参新增可选过期日期字段，格式为年-月-日（yyyy-MM-dd），发放积分时调用方可借此指定积分过期时间；字段未传时按积分中台默认效期规则处理，存量调用不受影响

## 结构
- [point-shop-sep-R019] `ScoreOperateParam.expireDate`：积分增减接口入参新增可选过期日期字段，格式为年-月-日（yyyy-MM-dd），发放积分时调用方可借此指定积分过期时间；字段未传时按积分中台默认效期规则处理，存量调用不受影响(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/business-rules.md#代码同步2026-11-point-shop-sep` |
