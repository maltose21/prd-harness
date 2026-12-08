---
schema_version: 1
id: MALL-RULE-039
type: business-rule
title: 订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：…
domain: mall
tags:
- 订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：仅有结束时间则向前三个月
- 均空则从现在向前三个月
- 仅有开始时间则向后三个月。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：仅有结束时间则向前三个月，均空则从现在向前三个月，仅有开始时间则向后三个月。
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-12-08-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R036
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 53
  legacy_end_line: 53
  last_verified_basis: legacy_last_verified
  code_anchor: QueryBuilderConverter 时间窗口补齐
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-12-08-fin-point-mall
  conclusion: 订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：仅有结束时间则向前三个月，均空则从现在向前三个月，仅有开始时间则向后三个月。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：…

## 定义
订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：仅有结束时间则向前三个月，均空则从现在向前三个月，仅有开始时间则向后三个月。

## 结构
- [fin-point-mall-R036] `QueryBuilderConverter 时间窗口补齐`：订单日志 ES 查询只传一侧时间或两侧均不传时自动补齐三个月窗口：仅有结束时间则向前三个月，均空则从现在向前三个月，仅有开始时间则向后三个月。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/exchange/repository/converter/QueryBuilderConverter.java:84#QueryBuilderConverter 时间窗口补齐,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-12-08-fin-point-mall` |
