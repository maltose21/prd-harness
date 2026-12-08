---
schema_version: 1
id: SEP-RULE-019
type: business-rule
title: B-JF-02 增加 activityId、延期前结束时间和起止时…
domain: finance
tags:
- B-JF-02
- jifen-soa
- business-rule
- 代码同步
- finance
summary: 增加 activityId、延期前结束时间和起止时间；日志新增 POOL_EXTENSION=36。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/jifen-soa.md#L182-L182
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-JF-02
  repo: jifen-soa
  commit:
  - 32bbfd82
  - 1938a773
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 增加 activityId、延期前结束时间和起止时间；日志新增 POOL_EXTENSION=36。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-JF-02
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- jifen-soa/jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ActivityRule.java:254-265
- jifen-soa/jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/LogOperateType.java:54-57
gaps:
- 动作
---

# B-JF-02 增加 activityId、延期前结束时间和起止时…

## 定义
增加 activityId、延期前结束时间和起止时间；日志新增 POOL_EXTENSION=36。

## 结构
增加 activityId、延期前结束时间和起止时间；日志新增 POOL_EXTENSION=36。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/jifen-soa.md#L182-L182` |
