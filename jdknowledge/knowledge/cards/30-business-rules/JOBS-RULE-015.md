---
schema_version: 1
id: JOBS-RULE-015
type: business-rule
title: jbeanAccount · business-rules · 豆…
domain: jobs
tags:
- business-rules
- 豆种有效期代码真相-jbeanAccount
- jobs
- jbeanAccount:business-rules#豆种有效期代码真相-jbeanAccount
summary: '[豆种有效期代码真相-jbeanAccount] - [jbeanAccount-R012] JposExpireCalculateServiceByAccountImpl.queryExprieJposMysqlResetHbase
  ：年度过期按"去年余额+当年支出"双维度组装计算（上年结余在次年底过期，当年新发不…'
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/business-rules.md#豆种有效期代码真相-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount:business-rules#豆种有效期代码真相-jbeanAccount
  legacy_type: section
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 27
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jbeanAccount
  rule_type: section
  trigger: 豆种有效期代码真相-jbeanAccount
  conclusion: '[豆种有效期代码真相-jbeanAccount] - [jbeanAccount-R012] JposExpireCalculateServiceByAccountImpl.queryExprieJposMysqlResetHbase
    ：年度过期按"去年余额+当年支出"双维度组装计算（上年结余在次年底过期，当年新发不…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jbeanAccount · business-rules · 豆…

## 定义
[豆种有效期代码真相-jbeanAccount] - [jbeanAccount-R012] JposExpireCalculateServiceByAccountImpl.queryExprieJposMysqlResetHbase ：年度过期按"去年余额+当年支出"双维度组装计算（上年结余在次年底过期，当年新发不…

## 结构
#### [豆种有效期代码真相-jbeanAccount]

- [jbeanAccount-R012] `JposExpireCalculateServiceByAccountImpl.queryExprieJposMysqlResetHbase`：年度过期按"去年余额+当年支出"双维度组装计算（上年结余在次年底过期，当年新发不当年过期），即年度FIFO口径；`queryExprieJposHbase` 同构校验 Hbase 与财务库两侧一致(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jbeanAccount/system_facts/business-rules.md#豆种有效期代码真相-jbeanAccount` |
