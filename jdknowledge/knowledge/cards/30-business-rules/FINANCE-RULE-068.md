---
schema_version: 1
id: FINANCE-RULE-068
type: business-rule
title: 豆池延期 RPC 契约扩展：ActivityRule 增加 act…
domain: finance
tags:
- 豆池延期 RPC 契约扩展：ActivityRule 增加 activityId、applyEndDate、startDate/endDate
- Activity 增加申请人 erpId
- 操作日志新增 POOL_EXTENSION=36。
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
summary: 豆池延期 RPC 契约扩展：ActivityRule 增加 activityId、applyEndDate、startDate/endDate，Activity 增加申请人 erpId，操作日志新增 POOL EXTENSION=36。
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/data-model.md#代码同步2026-12-08-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa-R021
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 36
  legacy_end_line: 36
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityRule 延期字段
  source: code
  repo: jifen-soa
  rule_type: rule
  trigger: 代码同步2026-12-08-jifen-soa
  conclusion: 豆池延期 RPC 契约扩展：ActivityRule 增加 activityId、applyEndDate、startDate/endDate，Activity 增加申请人 erpId，操作日志新增 POOL EXTENSION=36。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 豆池延期 RPC 契约扩展：ActivityRule 增加 act…

## 定义
豆池延期 RPC 契约扩展：ActivityRule 增加 activityId、applyEndDate、startDate/endDate，Activity 增加申请人 erpId，操作日志新增 POOL EXTENSION=36。

## 结构
- [jifen-soa-R021] `ActivityRule 延期字段`：豆池延期 RPC 契约扩展：ActivityRule 增加 activityId、applyEndDate、startDate/endDate，Activity 增加申请人 erpId，操作日志新增 POOL_EXTENSION=36。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ActivityRule.java:259#ActivityRule 延期字段；jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/LogOperateType.java:56#LogOperateType.POOL_EXTENSION,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/data-model.md#代码同步2026-12-08-jifen-soa` |
