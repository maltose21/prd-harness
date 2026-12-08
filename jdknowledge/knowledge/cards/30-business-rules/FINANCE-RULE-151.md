---
schema_version: 1
id: FINANCE-RULE-151
type: business-rule
title: marketingbeans · business-rules ·…（5）
domain: finance
tags:
- business-rules
- TRD-批次5-marketingbeans
- finance
- marketingbeans:business-rules#TRD-批次5-marketingbeans
summary: '[TRD-批次5-marketingbeans] - [marketingbeans-R019] ExpireNoticeTaskServiceImpl.expireNoticeWithDay :过期推送任务支持按开始日期、plusDays和库区间执行，2026策略改造要求读取高活/低活策略最大天数，无配置时兜底7天…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次5-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:business-rules#TRD-批次5-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 36
  legacy_end_line: 43
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次5-marketingbeans
  conclusion: '[TRD-批次5-marketingbeans] - [marketingbeans-R019] ExpireNoticeTaskServiceImpl.expireNoticeWithDay :过期推送任务支持按开始日期、plusDays和库区间执行，2026策略改造要求读取高活/低活策略最大天数，无配置时兜底7天…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · business-rules ·…（5）

## 定义
[TRD-批次5-marketingbeans] - [marketingbeans-R019] ExpireNoticeTaskServiceImpl.expireNoticeWithDay :过期推送任务支持按开始日期、plusDays和库区间执行，2026策略改造要求读取高活/低活策略最大天数，无配置时兜底7天…

## 结构
#### [TRD-批次5-marketingbeans]

- [marketingbeans-R019] `ExpireNoticeTaskServiceImpl.expireNoticeWithDay`:过期推送任务支持按开始日期、plusDays和库区间执行，2026策略改造要求读取高活/低活策略最大天数，无配置时兜底7天(来源:TRD-2026-H1-16-过期推送上线/功能点,代码已验证ExpireNoticeTaskServiceImpl.expireNoticeWithDay,last_verified:2026-09-06)。
- [marketingbeans-R020] `ChargeBackServiceImpl.chargeBack`:营销豆回滚先按pin+父单号抢10秒分布式锁，抢锁失败返回重复/稍后重试，避免并发回滚继续依赖唯一键报错兜底(来源:TRD-2025-Q1-26-死锁问题上线方案,代码已验证ChargeBackServiceImpl.chargeBack,last_verified:2026-09-06)。
- [marketingbeans-R021] `UserStatisticsServiceImpl.insertOrUpdateUserStatistics`:收支统计写入先以pin+uniqueId抢锁并插入幂等记录，再分别处理日/月统计，避免并发下非唯一索引更新放大死锁(来源:TRD-2025-Q2-35-非唯一索引更新死锁,代码已验证UserStatisticsServiceImpl.insertOrUpdateUserStatistics,last_verified:2026-09-06)。
- [marketingbeans-R022] `SingleExpireTaskServiceImpl.singleExpireHandle`:营销豆过期任务按pin/date处理单用户过期批次，并生成扣减流水和过期任务结果，不能把过期视为纯查询(来源:TRD-2025-Q2-28-过期worker,代码已验证SingleExpireTaskServiceImpl.singleExpireHandle,last_verified:2026-09-06)。
- [marketingbeans-R023] `ChargeBackServiceImpl.reverseChargeback`:营销豆逆向先写异步退单任务，遇到transactionCode唯一冲突返回重复交易，避免重复退款扩大资损(来源:TRD-2025-Q1-26-死锁问题上线方案,代码已验证ChargeBackServiceImpl.reverseChargeback,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次5-marketingbeans` |
