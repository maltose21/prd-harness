---
schema_version: 1
id: MALL-RULE-033
type: business-rule
title: PLUS异业商品8种账号模式，左提单右履约
domain: mall
tags:
- PLUS异业商品8种账号模式
- 左提单右履约
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: PLUS异业商品在商品扩展信息中配置账号模式（8种：手机号-手机号/京东pin-京东pin/openId-openId/QQ号-QQ号/微信号-微信号/京东pin-openId/京东pin-手机号/手机号-京东pin），模式左侧决定按什么账号提单、右侧决定按什么账号履约；其中手机号-手机号模式强制传手机号（见R011）
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R029
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 45
  legacy_end_line: 45
  last_verified_basis: legacy_last_verified
  code_anchor: WareBusinessService.checkWareCustomProductModel
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: PLUS异业商品在商品扩展信息中配置账号模式（8种：手机号-手机号/京东pin-京东pin/openId-openId/QQ号-QQ号/微信号-微信号/京东pin-openId/京东pin-手机号/手机号-京东pin），模式左侧决定按什么账号提单、右侧决定按什么账号履约；其中手机号-手机号模式强制传手机号（见R011）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# PLUS异业商品8种账号模式，左提单右履约

## 定义
PLUS异业商品在商品扩展信息中配置账号模式（8种：手机号-手机号/京东pin-京东pin/openId-openId/QQ号-QQ号/微信号-微信号/京东pin-openId/京东pin-手机号/手机号-京东pin），模式左侧决定按什么账号提单、右侧决定按什么账号履约；其中手机号-手机号模式强制传手机号（见R011）

## 结构
- [fin-point-mall-R029] `WareBusinessService.checkWareCustomProductModel`：PLUS异业商品在商品扩展信息中配置账号模式（8种：手机号-手机号/京东pin-京东pin/openId-openId/QQ号-QQ号/微信号-微信号/京东pin-openId/京东pin-手机号/手机号-京东pin），模式左侧决定按什么账号提单、右侧决定按什么账号履约；其中手机号-手机号模式强制传手机号（见R011）(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
