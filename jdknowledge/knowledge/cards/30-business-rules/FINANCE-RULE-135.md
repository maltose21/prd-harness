---
schema_version: 1
id: FINANCE-RULE-135
type: business-rule
title: 近 7 天过期豆大于阈值才触发短信通知，提醒类需求需要写阈值和触达…
domain: finance
tags:
- 近 7 天过期豆大于阈值才触发短信通知
- 提醒类需求需要写阈值和触达窗口
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 近 7 天过期豆大于阈值才触发短信通知，提醒类需求需要写阈值和触达窗口
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R006
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 12
  legacy_end_line: 12
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireNoticeTaskServiceImpl.executeTask
  source: code
  repo: marketingbeans
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 近 7 天过期豆大于阈值才触发短信通知，提醒类需求需要写阈值和触达窗口
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 近 7 天过期豆大于阈值才触发短信通知，提醒类需求需要写阈值和触达…

## 定义
近 7 天过期豆大于阈值才触发短信通知，提醒类需求需要写阈值和触达窗口

## 结构
- [marketingbeans-R006] `ExpireNoticeTaskServiceImpl.executeTask`：近 7 天过期豆大于阈值才触发短信通知，提醒类需求需要写阈值和触达窗口(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#业务规则要点` |
