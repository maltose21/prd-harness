---
schema_version: 1
id: SEP-RULE-030
type: business-rule
title: 商城批量黑名单/限制类管理由sepsoa服务承接，需求需与活动商品…
domain: sep
tags:
- 商城批量黑名单/限制类管理由sepsoa服务承接
- 需求需与活动商品配置分开描述
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 商城批量黑名单/限制类管理由sepsoa服务承接，需求需与活动商品配置分开描述
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R015
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 28
  legacy_end_line: 28
  last_verified_basis: legacy_last_verified
  code_anchor: SepShopExchangeManageServiceImpl.batchAddBlacklist
  source: TRD-批次1
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次1-jd-sep
  conclusion: 商城批量黑名单/限制类管理由sepsoa服务承接，需求需与活动商品配置分开描述
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 商城批量黑名单/限制类管理由sepsoa服务承接，需求需与活动商品…

## 定义
商城批量黑名单/限制类管理由sepsoa服务承接，需求需与活动商品配置分开描述

## 结构
- [jd-sep-R015] `SepShopExchangeManageServiceImpl.batchAddBlacklist`:商城批量黑名单/限制类管理由sepsoa服务承接，需求需与活动商品配置分开描述(来源:TRD-2025-Q3-18-促销驳回和支持白底图,代码已验证SepShopExchangeManageServiceImpl.batchAddBlacklist,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep` |
