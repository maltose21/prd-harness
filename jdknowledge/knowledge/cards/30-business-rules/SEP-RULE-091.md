---
schema_version: 1
id: SEP-RULE-091
type: business-rule
title: 流水查询出参透传 beginTime/endTime 有效期
domain: sep
tags:
- 流水查询出参透传 beginTime/endTime 有效期
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
- 对外服务
summary: 流水查询出参含 beginTime/endTime（本笔流水涉及豆的有效期起止），字段缺失为 null 时透传 null 不填默认值
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#代码同步2026-11-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware-R015
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 32
  legacy_end_line: 32
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanJsfFacadeImpl.queryTransactionBeans
  source: code
  repo: jposMiddleware
  rule_type: rule
  trigger: 代码同步2026-11-jposMiddleware
  conclusion: 流水查询出参含 beginTime/endTime（本笔流水涉及豆的有效期起止），字段缺失为 null 时透传 null 不填默认值
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 流水查询出参透传 beginTime/endTime 有效期

## 定义
流水查询出参含 beginTime/endTime（本笔流水涉及豆的有效期起止），字段缺失为 null 时透传 null 不填默认值

## 结构
- [jposMiddleware-R015] `JingBeanJsfFacadeImpl.queryTransactionBeans`：流水查询出参含 beginTime/endTime（本笔流水涉及豆的有效期起止），字段缺失为 null 时透传 null 不填默认值(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#代码同步2026-11-jposMiddleware` |
