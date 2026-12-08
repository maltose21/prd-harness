---
schema_version: 1
id: FINANCE-RULE-222
type: business-rule
title: 既有定向活动 PIN 上传新增预估交易号长度拦截：按 target…
domain: finance
tags:
- 既有定向活动 PIN 上传新增预估交易号长度拦截：按 target_award_/target_deduct_ + 最新活动 ID+1 + PIN + 两个业务单号逐行拼接
- 按 Java 字符超过 100 即整单拒绝；这是 admin 上传预检口径
- 与其他仓实际校验需分别记录。
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 既有定向活动 PIN 上传新增预估交易号长度拦截：按 target award /target deduct + 最新活动 ID+1 + PIN + 两个业务单号逐行拼接，按 Java 字符超过 100 即整单拒绝；这是 admin
  上传预检口径，与其他仓实际校验需分别记录。
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R036
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 53
  legacy_end_line: 53
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityFileActionApi.validationPinListEnhance
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 既有定向活动 PIN 上传新增预估交易号长度拦截：按 target award /target deduct + 最新活动 ID+1 + PIN + 两个业务单号逐行拼接，按 Java 字符超过 100 即整单拒绝；这是
    admin 上传预检口径，与其他仓实际校验需分别记录。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 既有定向活动 PIN 上传新增预估交易号长度拦截：按 target…

## 定义
既有定向活动 PIN 上传新增预估交易号长度拦截：按 target award /target deduct + 最新活动 ID+1 + PIN + 两个业务单号逐行拼接，按 Java 字符超过 100 即整单拒绝；这是 admin 上传预检口径，与其他仓实际校验需分别记录。

## 结构
- [newadmin.jpos-R036] `ActivityFileActionApi.validationPinListEnhance`：既有定向活动 PIN 上传新增预估交易号长度拦截：按 target_award_/target_deduct_ + 最新活动 ID+1 + PIN + 两个业务单号逐行拼接，按 Java 字符超过 100 即整单拒绝；这是 admin 上传预检口径，与其他仓实际校验需分别记录。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityFileActionApi.java:299#ActivityFileActionApi.validationPinListEnhance；newadmin.jpos:jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:20#TransactionCodeValidLengthUtil.invalidLength,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |
