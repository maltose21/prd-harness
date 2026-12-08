---
schema_version: 1
id: FINANCE-RULE-478
type: business-rule
title: 9997 暂不支持的操作日志类型
domain: finance
tags:
- '9997'
- 暂不支持的操作日志类型同左
- 与
- 用户未登录
- 重复
- finance
- finance-EC-9997-L567
summary: 暂不支持的操作日志类型｜用户提示：同左 ⚠️ 与「用户未登录」9997 重复
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#9xxx 系统级 / 页面 / 验签 / 用户态
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-EC-9997-L567
  legacy_type: error_code
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 567
  legacy_end_line: 567
  last_verified_basis: legacy_last_verified
  arch: jd-sep
  rule_type: error_code
  trigger: 9xxx 系统级 / 页面 / 验签 / 用户态
  conclusion: 暂不支持的操作日志类型｜用户提示：同左 ⚠️ 与「用户未登录」9997 重复
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 9997 暂不支持的操作日志类型

## 定义
暂不支持的操作日志类型｜用户提示：同左 ⚠️ 与「用户未登录」9997 重复

## 结构
| 9997 | 暂不支持的操作日志类型 | 同左 ⚠️ 与「用户未登录」9997 重复 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#9xxx 系统级 / 页面 / 验签 / 用户态` |
