---
schema_version: 1
id: SEP-RULE-090
type: business-rule
title: 明细查询不带总条数通道，paging 不回传 totalRow
domain: sep
tags:
- 明细查询不带总条数通道
- paging 不回传 totalRow
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
summary: 京豆明细查询有不带总条数通道，分页出参只含页号/页大小/页数，不回传流水总条数，用于前端不需要展示总条数的场景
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
  legacy_id: jposMiddleware-R014
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 31
  legacy_end_line: 31
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanJsfFacadeImpl.detailBeansNoCnt
  source: code
  repo: jposMiddleware
  rule_type: rule
  trigger: 代码同步2026-11-jposMiddleware
  conclusion: 京豆明细查询有不带总条数通道，分页出参只含页号/页大小/页数，不回传流水总条数，用于前端不需要展示总条数的场景
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 明细查询不带总条数通道，paging 不回传 totalRow

## 定义
京豆明细查询有不带总条数通道，分页出参只含页号/页大小/页数，不回传流水总条数，用于前端不需要展示总条数的场景

## 结构
- [jposMiddleware-R014] `JingBeanJsfFacadeImpl.detailBeansNoCnt`：京豆明细查询有不带总条数通道，分页出参只含页号/页大小/页数，不回传流水总条数，用于前端不需要展示总条数的场景(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#代码同步2026-11-jposMiddleware` |
