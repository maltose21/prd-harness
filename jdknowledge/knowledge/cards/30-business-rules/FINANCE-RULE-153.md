---
schema_version: 1
id: FINANCE-RULE-153
type: business-rule
title: 营销豆回滚先按pin+父单号抢10秒分布式锁，抢锁失败返回重复/稍…
domain: finance
tags:
- 营销豆回滚先按pin+父单号抢10秒分布式锁
- 抢锁失败返回重复/稍后重试
- 避免并发回滚继续依赖唯一键报错兜底
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 营销豆回滚先按pin+父单号抢10秒分布式锁，抢锁失败返回重复/稍后重试，避免并发回滚继续依赖唯一键报错兜底
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次5-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R020
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 39
  legacy_end_line: 39
  last_verified_basis: legacy_last_verified
  code_anchor: ChargeBackServiceImpl.chargeBack
  source: TRD-批次5
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次5-marketingbeans
  conclusion: 营销豆回滚先按pin+父单号抢10秒分布式锁，抢锁失败返回重复/稍后重试，避免并发回滚继续依赖唯一键报错兜底
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 营销豆回滚先按pin+父单号抢10秒分布式锁，抢锁失败返回重复/稍…

## 定义
营销豆回滚先按pin+父单号抢10秒分布式锁，抢锁失败返回重复/稍后重试，避免并发回滚继续依赖唯一键报错兜底

## 结构
- [marketingbeans-R020] `ChargeBackServiceImpl.chargeBack`:营销豆回滚先按pin+父单号抢10秒分布式锁，抢锁失败返回重复/稍后重试，避免并发回滚继续依赖唯一键报错兜底(来源:TRD-2025-Q1-26-死锁问题上线方案,代码已验证ChargeBackServiceImpl.chargeBack,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次5-marketingbeans` |
