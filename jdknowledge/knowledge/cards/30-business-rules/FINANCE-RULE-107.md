---
schema_version: 1
id: FINANCE-RULE-107
type: business-rule
title: 应急预案支持按pin等条件查询兑换失败清单，人工修复前必须先定位失…
domain: finance
tags:
- 应急预案支持按pin等条件查询兑换失败清单
- 人工修复前必须先定位失败交易记录
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 应急预案支持按pin等条件查询兑换失败清单，人工修复前必须先定位失败交易记录
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次5-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R014
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 30
  legacy_end_line: 30
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanTransFacadeImpl.queryFailTansLog
  source: TRD-批次5
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次5-jingbean-core
  conclusion: 应急预案支持按pin等条件查询兑换失败清单，人工修复前必须先定位失败交易记录
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 应急预案支持按pin等条件查询兑换失败清单，人工修复前必须先定位失…

## 定义
应急预案支持按pin等条件查询兑换失败清单，人工修复前必须先定位失败交易记录

## 结构
- [jingbean-core-R014] `JingBeanTransFacadeImpl.queryFailTansLog`:应急预案支持按pin等条件查询兑换失败清单，人工修复前必须先定位失败交易记录(来源:TRD-2025-Q1-10-积分兑京豆应急预案,代码已验证JingBeanTransFacadeImpl.queryFailTansLog,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次5-jingbean-core` |
