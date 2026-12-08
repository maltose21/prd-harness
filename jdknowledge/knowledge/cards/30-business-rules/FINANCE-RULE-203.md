---
schema_version: 1
id: FINANCE-RULE-203
type: business-rule
title: 六类审批灰度分流走joysky，失败回退老OA，DUCC可降级
domain: finance
tags:
- 六类审批灰度分流走joysky
- 失败回退老OA
- DUCC可降级
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 京豆活动审批提交按灰度分流——创建/修改/追加京豆/接口权限变更/单笔发豆阈值/活动预警阈值六类审批，灰度命中走joysky独立流程（各自独立processKey），joysky提交失败自动回退老OA不中断审批发起；灰度按申请人ERP哈希取模百分比判定，DUCC支持joyskyDegrade降级开关一键全回老OA；P…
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
  legacy_id: newadmin.jpos-R015
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 32
  legacy_end_line: 32
  last_verified_basis: legacy_last_verified
  code_anchor: ApprovalDispatcher.postData
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: 京豆活动审批提交按灰度分流——创建/修改/追加京豆/接口权限变更/单笔发豆阈值/活动预警阈值六类审批，灰度命中走joysky独立流程（各自独立processKey），joysky提交失败自动回退老OA不中断审批发起；灰度按申请人ERP哈希取模百分比判定，DUCC支持joyskyDegrade降级开关一键全回老OA；P…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 六类审批灰度分流走joysky，失败回退老OA，DUCC可降级

## 定义
京豆活动审批提交按灰度分流——创建/修改/追加京豆/接口权限变更/单笔发豆阈值/活动预警阈值六类审批，灰度命中走joysky独立流程（各自独立processKey），joysky提交失败自动回退老OA不中断审批发起；灰度按申请人ERP哈希取模百分比判定，DUCC支持joyskyDegrade降级开关一键全回老OA；P…

## 结构
- [newadmin.jpos-R015] `ApprovalDispatcher.postData`：京豆活动审批提交按灰度分流——创建/修改/追加京豆/接口权限变更/单笔发豆阈值/活动预警阈值六类审批，灰度命中走joysky独立流程（各自独立processKey），joysky提交失败自动回退老OA不中断审批发起；灰度按申请人ERP哈希取模百分比判定，DUCC支持joyskyDegrade降级开关一键全回老OA；PRD中审批链路需求必须写明灰度期间新老OA并存与回退语义(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |
