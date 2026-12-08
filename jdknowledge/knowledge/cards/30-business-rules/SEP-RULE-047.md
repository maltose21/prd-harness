---
schema_version: 1
id: SEP-RULE-047
type: business-rule
title: 批量选品查询单次最多100个、只返回正常活动商品并给可追加数量
domain: sep
tags:
- 批量选品查询单次最多100个、只返回正常活动商品并给可追加数量
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 批量选品查询活动商品单次最多100个活动商品id、一次返回全部命中结果（无分页），只返回活动状态正常的商品，活动不存在/非正常/入参未命中的id记入skipped列表返回，同时返回每项当前可追加数量（可用库存减预占库存，不足记0）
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
  legacy_id: jd-sep-R030
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 49
  legacy_end_line: 49
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareQueryWareForBatchHandler.doProcess
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 批量选品查询活动商品单次最多100个活动商品id、一次返回全部命中结果（无分页），只返回活动状态正常的商品，活动不存在/非正常/入参未命中的id记入skipped列表返回，同时返回每项当前可追加数量（可用库存减预占库存，不足记0）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 批量选品查询单次最多100个、只返回正常活动商品并给可追加数量

## 定义
批量选品查询活动商品单次最多100个活动商品id、一次返回全部命中结果（无分页），只返回活动状态正常的商品，活动不存在/非正常/入参未命中的id记入skipped列表返回，同时返回每项当前可追加数量（可用库存减预占库存，不足记0）

## 结构
- [jd-sep-R030] `ActivityWareQueryWareForBatchHandler.doProcess`：批量选品查询活动商品单次最多100个活动商品id、一次返回全部命中结果（无分页），只返回活动状态正常的商品，活动不存在/非正常/入参未命中的id记入skipped列表返回，同时返回每项当前可追加数量（可用库存减预占库存，不足记0）(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
