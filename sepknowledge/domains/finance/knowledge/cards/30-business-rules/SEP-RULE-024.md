---
schema_version: 1
id: SEP-RULE-024
type: business-rule
title: B-MKT-01 全部改按 Java 字符不超过93；为最长 _o…
domain: finance
tags:
- B-MKT-01
- marketingbeans
- business-rule
- 代码同步
- finance
summary: 全部改按 Java 字符不超过93；为最长 _origin/_target 后缀留7字，_BACK/_EX 也不超 varchar(100)，并补拒绝原因日志。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/marketingbeans.md#L120-L120
- applications/point-pay/knowledge/common-risks.md#L32-L32
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-MKT-01
  repo: marketingbeans
  commit:
  - 9b8cea578
  - 10fea262e579
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 全部改按 Java 字符不超过93；为最长 _origin/_target 后缀留7字，_BACK/_EX 也不超 varchar(100)，并补拒绝原因日志。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-MKT-01
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- marketingbeans/marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/Constants.java:74-80
- marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:633-646
- marketingbeans/marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/RollBackServiceImpl.java:433-447
gaps:
- 动作
---

# B-MKT-01 全部改按 Java 字符不超过93；为最长 _o…

## 定义
全部改按 Java 字符不超过93；为最长 _origin/_target 后缀留7字，_BACK/_EX 也不超 varchar(100)，并补拒绝原因日志。

## 结构
全部改按 Java 字符不超过93；为最长 _origin/_target 后缀留7字，_BACK/_EX 也不超 varchar(100)，并补拒绝原因日志。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/marketingbeans.md#L120-L120` |
