---
schema_version: 1
id: SEP-RULE-050
type: business-rule
title: 兑换资格新增企业购用户专用校验与错误文案
domain: sep
tags:
- 兑换资格新增企业购用户专用校验与错误文案
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
- 积分商城
summary: 兑换资格校验新增企业购用户类型，非企业购用户兑换时返回"只有企业购用户才可参与兑换"专用错误文案（与PLUS会员校验并列的独立校验项），人群资格类PRD需列全PLUS会员/人群包/企业购三类校验
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R033
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 52
  legacy_end_line: 52
  last_verified_basis: legacy_last_verified
  code_anchor: OutSepServiceImpl.submitExchangeOrder
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 兑换资格校验新增企业购用户类型，非企业购用户兑换时返回"只有企业购用户才可参与兑换"专用错误文案（与PLUS会员校验并列的独立校验项），人群资格类PRD需列全PLUS会员/人群包/企业购三类校验
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换资格新增企业购用户专用校验与错误文案

## 定义
兑换资格校验新增企业购用户类型，非企业购用户兑换时返回"只有企业购用户才可参与兑换"专用错误文案（与PLUS会员校验并列的独立校验项），人群资格类PRD需列全PLUS会员/人群包/企业购三类校验

## 结构
- [jd-sep-R033] `OutSepServiceImpl.submitExchangeOrder`：兑换资格校验新增企业购用户类型，非企业购用户兑换时返回"只有企业购用户才可参与兑换"专用错误文案（与PLUS会员校验并列的独立校验项），人群资格类PRD需列全PLUS会员/人群包/企业购三类校验(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
