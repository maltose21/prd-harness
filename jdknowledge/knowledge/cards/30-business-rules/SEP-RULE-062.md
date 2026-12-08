---
schema_version: 1
id: SEP-RULE-062
type: business-rule
title: 管理端新增积压 Saga 查询与单事务手动恢复代理：查询默认 10…
domain: sep
tags:
- 管理端新增积压 Saga 查询与单事务手动恢复代理：查询默认 10 条、最大 50 条
- 支持积压分钟数/事务类型/兑换单及游标；恢复只传 txId 给 fin-point-mall
- jd-sep 不实现恢复策略。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 管理端新增积压 Saga 查询与单事务手动恢复代理：查询默认 10 条、最大 50 条，支持积压分钟数/事务类型/兑换单及游标；恢复只传 txId 给 fin-point-mall，jd-sep 不实现恢复策略。
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/capabilities.md#代码同步2026-12-08-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R042
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/capabilities.md
  legacy_line: 58
  legacy_end_line: 58
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderRecoveryController
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-12-08-jd-sep
  conclusion: 管理端新增积压 Saga 查询与单事务手动恢复代理：查询默认 10 条、最大 50 条，支持积压分钟数/事务类型/兑换单及游标；恢复只传 txId 给 fin-point-mall，jd-sep 不实现恢复策略。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 管理端新增积压 Saga 查询与单事务手动恢复代理：查询默认 10…

## 定义
管理端新增积压 Saga 查询与单事务手动恢复代理：查询默认 10 条、最大 50 条，支持积压分钟数/事务类型/兑换单及游标；恢复只传 txId 给 fin-point-mall，jd-sep 不实现恢复策略。

## 结构
- [jd-sep-R042] `ExchangeOrderRecoveryController`：管理端新增积压 Saga 查询与单事务手动恢复代理：查询默认 10 条、最大 50 条，支持积压分钟数/事务类型/兑换单及游标；恢复只传 txId 给 fin-point-mall，jd-sep 不实现恢复策略。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-man/src/main/java/com/jd/sep/man/api/controller/pointmall/ExchangeOrderRecoveryController.java:61#ExchangeOrderRecoveryController,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/capabilities.md#代码同步2026-12-08-jd-sep` |
