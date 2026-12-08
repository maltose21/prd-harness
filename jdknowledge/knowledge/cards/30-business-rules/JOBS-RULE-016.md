---
schema_version: 1
id: JOBS-RULE-016
type: business-rule
title: 年度过期按去年余额+当年支出双维度组装（年度FIFO），Hbase…
domain: jobs
tags:
- 年度过期按去年余额+当年支出双维度组装（年度FIFO）
- Hbase与财务库两侧同构校验
- 台账
- 明细
- 流水
- 查询
- expire
- balance
summary: 年度过期按"去年余额+当年支出"双维度组装计算（上年结余在次年底过期，当年新发不当年过期），即年度FIFO口径； queryExprieJposHbase 同构校验 Hbase 与财务库两侧一致
confidence: tentative
source_refs:
- applications/jbeanAccount/system_facts/business-rules.md#豆种有效期代码真相-jbeanAccount
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jbeanAccount-R012
  legacy_type: rule
  legacy_path: applications/jbeanAccount/system_facts/business-rules.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: JposExpireCalculateServiceByAccountImpl.queryExprieJposMysqlResetHbase
  source: code
  repo: jbeanAccount
  rule_type: rule
  trigger: 豆种有效期代码真相-jbeanAccount
  conclusion: 年度过期按"去年余额+当年支出"双维度组装计算（上年结余在次年底过期，当年新发不当年过期），即年度FIFO口径； queryExprieJposHbase 同构校验 Hbase 与财务库两侧一致
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 年度过期按去年余额+当年支出双维度组装（年度FIFO），Hbase…

## 定义
年度过期按"去年余额+当年支出"双维度组装计算（上年结余在次年底过期，当年新发不当年过期），即年度FIFO口径； queryExprieJposHbase 同构校验 Hbase 与财务库两侧一致

## 结构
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
