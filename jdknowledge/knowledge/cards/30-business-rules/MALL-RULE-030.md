---
schema_version: 1
id: MALL-RULE-030
type: business-rule
title: 成本分摊仅京豆通业务组写入通下商品XML
domain: mall
tags:
- 成本分摊仅京豆通业务组写入通下商品XML
- plus
- PLUS会员
- 资产侧
- 验资
- 积分洗京豆
- 资产洗豆
- 积分商城
summary: 促销/京豆成本分摊信息仅京豆通业务组写入通下商品XML，非京豆通业务组跳过不写，成本分摊相关需求需先确认店铺业务组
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
  legacy_id: fin-point-mall-R026
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 42
  legacy_end_line: 42
  last_verified_basis: legacy_last_verified
  code_anchor: JdPassSubmitOrderGatewayImpl.writeCostInProductXML
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: 促销/京豆成本分摊信息仅京豆通业务组写入通下商品XML，非京豆通业务组跳过不写，成本分摊相关需求需先确认店铺业务组
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 成本分摊仅京豆通业务组写入通下商品XML

## 定义
促销/京豆成本分摊信息仅京豆通业务组写入通下商品XML，非京豆通业务组跳过不写，成本分摊相关需求需先确认店铺业务组

## 结构
- [fin-point-mall-R026] `JdPassSubmitOrderGatewayImpl.writeCostInProductXML`：促销/京豆成本分摊信息仅京豆通业务组写入通下商品XML，非京豆通业务组跳过不写，成本分摊相关需求需先确认店铺业务组(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
