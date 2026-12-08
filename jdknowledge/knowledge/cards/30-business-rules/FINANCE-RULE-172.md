---
schema_version: 1
id: FINANCE-RULE-172
type: business-rule
title: 营销豆发/扣/退/回滚入口的 transactionCode 上限…
domain: finance
tags:
- 营销豆发/扣/退/回滚入口的 transactionCode 上限由 UTF-8 100 字节改为 93 个 Java 字符
- 93 通过、94 拒绝；93 为 varchar(100) 预留最长 _origin/_target 7 字符
- 兼容 _BACK(5) 与 _EX(3)；拒绝日志补 reason/charLen/max 等诊断信息。
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 营销豆发/扣/退/回滚入口的 transactionCode 上限由 UTF-8 100 字节改为 93 个 Java 字符，93 通过、94 拒绝；93 为 varchar(100) 预留最长 origin/ target
  7 字符，兼容 BACK(5) 与 EX(3)；拒绝日志补 reason/charLen/m…
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#代码同步2026-12-08-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R035
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 66
  legacy_end_line: 66
  last_verified_basis: legacy_last_verified
  code_anchor: Constants.TRANSACTION_CODE_LENGTH_MAX
  source: code
  repo: marketingbeans
  rule_type: rule
  trigger: 代码同步2026-12-08-marketingbeans
  conclusion: 营销豆发/扣/退/回滚入口的 transactionCode 上限由 UTF-8 100 字节改为 93 个 Java 字符，93 通过、94 拒绝；93 为 varchar(100) 预留最长 origin/ target
    7 字符，兼容 BACK(5) 与 EX(3)；拒绝日志补 reason/charLen/m…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 营销豆发/扣/退/回滚入口的 transactionCode 上限…

## 定义
营销豆发/扣/退/回滚入口的 transactionCode 上限由 UTF-8 100 字节改为 93 个 Java 字符，93 通过、94 拒绝；93 为 varchar(100) 预留最长 origin/ target 7 字符，兼容 BACK(5) 与 EX(3)；拒绝日志补 reason/charLen/m…

## 结构
- [marketingbeans-R035] `Constants.TRANSACTION_CODE_LENGTH_MAX`：营销豆发/扣/退/回滚入口的 transactionCode 上限由 UTF-8 100 字节改为 93 个 Java 字符，93 通过、94 拒绝；93 为 varchar(100) 预留最长 _origin/_target 7 字符，兼容 _BACK(5) 与 _EX(3)；拒绝日志补 reason/charLen/max 等诊断信息。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:10fea262e5793ade09c6af769cc4635abf0c7273;代码证据:marketingbeans:marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/Constants.java:76#Constants.TRANSACTION_CODE_LENGTH_MAX；marketingbeans:marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:637#IncomeServiceImpl.isIllegalParameters,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#代码同步2026-12-08-marketingbeans` |
