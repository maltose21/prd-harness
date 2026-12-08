---
schema_version: 1
id: FINANCE-RULE-200
type: business-rule
title: 扣除场景pin余额逐行校验，不足按实际余额扣，产出全量/不足两份明…
domain: finance
tags:
- 扣除场景pin余额逐行校验
- 不足按实际余额扣
- 产出全量/不足两份明细文件
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 定向活动扣除场景上传pin文件时会逐行校验账户京豆余额——余额充足按上传数扣、余额不足按账户实际余额扣并将该pin记入"不够扣除"名单；同一pin重复出现时按pin+businessBill1+businessBill2维度在内存中累计扣减模拟余额，避免重复查询账户；校验产出全量扣除明细与不足扣除明细两份Excel上…
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-03'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R012
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityTargetAccountVerificationImpl.valitedItemComparePinAccountJingbeans
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: 定向活动扣除场景上传pin文件时会逐行校验账户京豆余额——余额充足按上传数扣、余额不足按账户实际余额扣并将该pin记入"不够扣除"名单；同一pin重复出现时按pin+businessBill1+businessBill2维度在内存中累计扣减模拟余额，避免重复查询账户；校验产出全量扣除明细与不足扣除明细两份Excel上…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 扣除场景pin余额逐行校验，不足按实际余额扣，产出全量/不足两份明…

## 定义
定向活动扣除场景上传pin文件时会逐行校验账户京豆余额——余额充足按上传数扣、余额不足按账户实际余额扣并将该pin记入"不够扣除"名单；同一pin重复出现时按pin+businessBill1+businessBill2维度在内存中累计扣减模拟余额，避免重复查询账户；校验产出全量扣除明细与不足扣除明细两份Excel上…

## 结构
- [newadmin.jpos-R012] `ActivityTargetAccountVerificationImpl.valitedItemComparePinAccountJingbeans`：定向活动扣除场景上传pin文件时会逐行校验账户京豆余额——余额充足按上传数扣、余额不足按账户实际余额扣并将该pin记入"不够扣除"名单；同一pin重复出现时按pin+businessBill1+businessBill2维度在内存中累计扣减模拟余额，避免重复查询账户；校验产出全量扣除明细与不足扣除明细两份Excel上传JSS供下载，PRD中扣除类需求必须描述余额不足时的实际扣豆口径与两份明细文件(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |
