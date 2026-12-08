---
schema_version: 1
id: SEP-RULE-083
type: business-rule
title: PC明细查询会补site、callerId、businessId、…
domain: sep
tags:
- PC明细查询会补site、callerId、businessId、key、domain和languageType并生成签名后调用detailBeans
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
- 对外服务
summary: PC明细查询会补site、callerId、businessId、key、domain和languageType并生成签名后调用detailBeans
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware-R008
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: PersonDetailController.getDetail
  source: TRD-批次4
  repo: jposMiddleware
  rule_type: rule
  trigger: TRD-批次4-jposMiddleware
  conclusion: PC明细查询会补site、callerId、businessId、key、domain和languageType并生成签名后调用detailBeans
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# PC明细查询会补site、callerId、businessId、…

## 定义
PC明细查询会补site、callerId、businessId、key、domain和languageType并生成签名后调用detailBeans

## 结构
- [jposMiddleware-R008] `PersonDetailController.getDetail`：PC明细查询会补site、callerId、businessId、key、domain和languageType并生成签名后调用detailBeans(来源:TRD-2025-其他-PC前后端分离,代码已验证PersonDetailController.getDetail,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware` |
