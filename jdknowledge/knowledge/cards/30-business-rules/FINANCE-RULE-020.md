---
schema_version: 1
id: FINANCE-RULE-020
type: business-rule
title: bean-deduction-rule · business-ru…（5）
domain: finance
tags:
- business-rules
- 商品标识黑名单-代码真相
- finance
- bean-deduction-rule:business-rules#商品标识黑名单-代码真相
summary: '[商品标识黑名单-代码真相] - [bean-deduction-rule-R016] WaresFlagBlacklistManagerImpl.addWaresFlagBlacklist ：后台维护商品标识黑名单（站点+渠道+商品标记维度），新增/停用走站点渠道校验+事务内更新，与规则表达式联动（
  ruleExp…'
confidence: tentative
source_refs:
- applications/bean-deduction-rule/system_facts/business-rules.md#商品标识黑名单-代码真相
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: bean-deduction-rule:business-rules#商品标识黑名单-代码真相
  legacy_type: section
  legacy_path: applications/bean-deduction-rule/system_facts/business-rules.md
  legacy_line: 33
  legacy_end_line: 36
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: bean-deduction-rule
  rule_type: section
  trigger: 商品标识黑名单-代码真相
  conclusion: '[商品标识黑名单-代码真相] - [bean-deduction-rule-R016] WaresFlagBlacklistManagerImpl.addWaresFlagBlacklist ：后台维护商品标识黑名单（站点+渠道+商品标记维度），新增/停用走站点渠道校验+事务内更新，与规则表达式联动（
    ruleExp…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# bean-deduction-rule · business-ru…（5）

## 定义
[商品标识黑名单-代码真相] - [bean-deduction-rule-R016] WaresFlagBlacklistManagerImpl.addWaresFlagBlacklist ：后台维护商品标识黑名单（站点+渠道+商品标记维度），新增/停用走站点渠道校验+事务内更新，与规则表达式联动（ ruleExp…

## 结构
#### [商品标识黑名单-代码真相]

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
