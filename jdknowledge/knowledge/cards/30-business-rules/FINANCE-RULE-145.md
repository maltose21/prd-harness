---
schema_version: 1
id: FINANCE-RULE-145
type: business-rule
title: 扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失…
domain: finance
tags:
- 扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: 扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert；该死锁是旁路统计链路，不应被写成marketing detail task插入超时根因
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次4-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R013
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: UserStatisticsServiceImpl.insertOrUpdateUserStatistics
  source: TRD-批次4
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次4-marketingbeans
  conclusion: 扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert；该死锁是旁路统计链路，不应被写成marketing detail task插入超时根因
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失…

## 定义
扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert；该死锁是旁路统计链路，不应被写成marketing detail task插入超时根因

## 结构
- [marketingbeans-R013] `UserStatisticsServiceImpl.insertOrUpdateUserStatistics`：扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert；该死锁是旁路统计链路，不应被写成marketing_detail_task插入超时根因(来源:TRD-2025-Q1-04-扣豆接口性能排查,代码已验证UserStatisticsServiceImpl.insertOrUpdateUserStatistics,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次4-marketingbeans` |
