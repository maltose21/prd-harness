---
schema_version: 1
id: SEP-RULE-085
type: business-rule
title: TRD-2025-Q2-32规则：PC京豆页“不展示流水总条数”新…
domain: sep
tags:
- TRD-2025-Q2-32规则：PC京豆页“不展示流水总条数”新增NoCount类查询能力
- 上
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
summary: TRD-2025-Q2-32规则：PC京豆页“不展示流水总条数”新增NoCount类查询能力，上线文档要求SDK先发版、服务端分批发布并观察UMP（2026-11 已代码确认落地，见 [jposMiddleware-R014]）
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware-R010
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: '[无代码锚点,业务规则]（已代码确认，见R014）'
  source: TRD-批次4
  repo: jposMiddleware
  rule_type: rule
  trigger: TRD-批次4-jposMiddleware
  conclusion: TRD-2025-Q2-32规则：PC京豆页“不展示流水总条数”新增NoCount类查询能力，上线文档要求SDK先发版、服务端分批发布并观察UMP（2026-11 已代码确认落地，见 [jposMiddleware-R014]）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# TRD-2025-Q2-32规则：PC京豆页“不展示流水总条数”新…

## 定义
TRD-2025-Q2-32规则：PC京豆页“不展示流水总条数”新增NoCount类查询能力，上线文档要求SDK先发版、服务端分批发布并观察UMP（2026-11 已代码确认落地，见 [jposMiddleware-R014]）

## 结构
- [jposMiddleware-R010] TRD-2025-Q2-32规则：PC京豆页“不展示流水总条数”新增NoCount类查询能力，上线文档要求SDK先发版、服务端分批发布并观察UMP（2026-11 已代码确认落地，见 [jposMiddleware-R014]）(来源:TRD-2025-Q2-32,代码已确认JingBeanJsfFacadeImpl.detailBeansNoCnt,last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware` |
