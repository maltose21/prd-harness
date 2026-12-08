---
schema_version: 1
id: FINANCE-RULE-021
type: business-rule
title: 后台维护商品标识黑名单（站点+渠道+标记维度），与规则表达式联动
domain: finance
tags:
- 后台维护商品标识黑名单（站点+渠道+标记维度）
- 与规则表达式联动
- 消费
- 扣减
- 抵扣
- 使用京豆
- 扣豆
- 强制消费
summary: 后台维护商品标识黑名单（站点+渠道+商品标记维度），新增/停用走站点渠道校验+事务内更新，与规则表达式联动（ ruleExpressionService ）；2023 用豆 SKU 黑名单需求已落地为该能力
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/business-rules.md#商品标识黑名单-代码真相
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule-R016
  legacy_type: rule
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 35
  legacy_end_line: 35
  last_verified_basis: legacy_last_verified
  code_anchor: WaresFlagBlacklistManagerImpl.addWaresFlagBlacklist
  source: code
  repo: bean-deduction-rule
  rule_type: rule
  trigger: 商品标识黑名单-代码真相
  conclusion: 后台维护商品标识黑名单（站点+渠道+商品标记维度），新增/停用走站点渠道校验+事务内更新，与规则表达式联动（ ruleExpressionService ）；2023 用豆 SKU 黑名单需求已落地为该能力
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 后台维护商品标识黑名单（站点+渠道+标记维度），与规则表达式联动

## 定义
后台维护商品标识黑名单（站点+渠道+商品标记维度），新增/停用走站点渠道校验+事务内更新，与规则表达式联动（ ruleExpressionService ）；2023 用豆 SKU 黑名单需求已落地为该能力

## 结构
- [bean-deduction-rule-R016] `WaresFlagBlacklistManagerImpl.addWaresFlagBlacklist`：后台维护商品标识黑名单（站点+渠道+商品标记维度），新增/停用走站点渠道校验+事务内更新，与规则表达式联动（`ruleExpressionService`）；2023 用豆 SKU 黑名单需求已落地为该能力(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/bean-deduction-rule/system_facts/business-rules.md#商品标识黑名单-代码真相` |
