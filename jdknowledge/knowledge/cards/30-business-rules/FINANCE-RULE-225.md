---
schema_version: 1
id: FINANCE-RULE-225
type: business-rule
title: 业务报备负责人校验从“负责人存在且手机号必填”调整为只校验业务/研…
domain: finance
tags:
- 业务报备负责人校验从“负责人存在且手机号必填”调整为只校验业务/研发/产品负责人存在；手机号不再是保存前提。
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
- 预算审批
summary: 业务报备负责人校验从“负责人存在且手机号必填”调整为只校验业务/研发/产品负责人存在；手机号不再是保存前提。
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
  legacy_id: newadmin.jpos-R039
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 56
  legacy_end_line: 56
  last_verified_basis: legacy_last_verified
  code_anchor: BusinessInfoRecordActionApi 保存校验
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 业务报备负责人校验从“负责人存在且手机号必填”调整为只校验业务/研发/产品负责人存在；手机号不再是保存前提。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 业务报备负责人校验从“负责人存在且手机号必填”调整为只校验业务/研…

## 定义
业务报备负责人校验从“负责人存在且手机号必填”调整为只校验业务/研发/产品负责人存在；手机号不再是保存前提。

## 结构
- [newadmin.jpos-R039] `BusinessInfoRecordActionApi 保存校验`：业务报备负责人校验从“负责人存在且手机号必填”调整为只校验业务/研发/产品负责人存在；手机号不再是保存前提。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/business/BusinessInfoRecordActionApi.java:140#BusinessInfoRecordActionApi 保存校验,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-12-08-newadmin.jpos` |
