---
schema_version: 1
id: FINANCE-RULE-469
type: business-rule
title: error-codes · 9xxx 系统级 / 页面 / 验签…
domain: finance
tags:
- error-codes
- 9xxx 系统级 / 页面 / 验签 /
- finance
- finance:error-codes.md#9xxx 系统级 / 页面 / 验签 / 用户态
summary: 9xxx 系统级 / 页面 / 验签 / 用户态
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#9xxx 系统级 / 页面 / 验签 / 用户态
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#9xxx 系统级 / 页面 / 验签 / 用户态
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 555
  legacy_end_line: 570
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 9xxx 系统级 / 页面 / 验签 / 用户态
  conclusion: 9xxx 系统级 / 页面 / 验签 / 用户态
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 9xxx 系统级 / 页面 / 验签…

## 定义
9xxx 系统级 / 页面 / 验签 / 用户态

## 结构
##### 9xxx 系统级 / 页面 / 验签 / 用户态

| code | 内部信息 | 用户提示 |
|------|---------|---------|
| 9001 | 未查询到业务类型信息 | 未查询到业务类型信息 |
| 9991 | 此时排队兑换的人太多，休息一会儿再试试吧~~~ | 同左 |
| 9992 | 没有相应预览页面 | 没有相应预览页面 |
| 9993 | 没有生效的活动页面 | 没有生效的活动页面 |
| 9994 | 验签失败 | 验签失败 |
| 9995 | 外部业务类型错误 | 外部业务类型错误 |
| 9996 | 用户PIN异常 | 用户PIN异常 |
| 9997 | 用户未登录 | 用户未登录 |
| 9997 | 暂不支持的操作日志类型 | 同左 ⚠️ 与「用户未登录」9997 重复 |
| 9998 | 参数不正确 | 参数不正确 |
| 9999 | 此时排队兑换的人太多，休息一会儿再试试吧~~~（系统级错误） | 同左 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#9xxx 系统级 / 页面 / 验签 / 用户态` |
