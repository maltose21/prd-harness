---
schema_version: 1
id: FINANCE-RULE-144
type: business-rule
title: marketingbeans · business-rules ·…（4）
domain: finance
tags:
- business-rules
- TRD-批次4-marketingbeans
- finance
- marketingbeans:business-rules#TRD-批次4-marketingbeans
summary: '[TRD-批次4-marketingbeans] - [marketingbeans-R013] UserStatisticsServiceImpl.insertOrUpdateUserStatistics ：扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert；该死锁是旁路统计链路，不…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次4-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:business-rules#TRD-批次4-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 27
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次4-marketingbeans
  conclusion: '[TRD-批次4-marketingbeans] - [marketingbeans-R013] UserStatisticsServiceImpl.insertOrUpdateUserStatistics ：扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert；该死锁是旁路统计链路，不…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · business-rules ·…（4）

## 定义
[TRD-批次4-marketingbeans] - [marketingbeans-R013] UserStatisticsServiceImpl.insertOrUpdateUserStatistics ：扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert；该死锁是旁路统计链路，不…

## 结构
#### [TRD-批次4-marketingbeans]

- [marketingbeans-R013] `UserStatisticsServiceImpl.insertOrUpdateUserStatistics`：扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert；该死锁是旁路统计链路，不应被写成marketing_detail_task插入超时根因(来源:TRD-2025-Q1-04-扣豆接口性能排查,代码已验证UserStatisticsServiceImpl.insertOrUpdateUserStatistics,last_verified:2026-09-06)。
- [marketingbeans-R014] `HistoryDataDaoImpl.getCustomerTransDetailCount`：历史流水查询依赖历史库count能力，GetConnectionTimeoutException类问题会直接影响交易明细总数/分页展示，PRD需写明查询降级或重试口径(来源:TRD-2025-Q1-16-台账连接超时,代码已验证HistoryDataDaoImpl.getCustomerTransDetailCount,last_verified:2026-09-06)。
- [marketingbeans-R015] `ConsumeTaskServiceImpl.executeTask`：营销豆扣除异步任务失败需保留任务可重试和告警闭环，不能把扣除链路描述为写入后同步完成(来源:TRD-2025-Q4-单库扣除异常,代码已验证ConsumeTaskServiceImpl.executeTask,last_verified:2026-09-06)。
- [marketingbeans-R016] `MarketingBeanMapper.updateBatchMarketingBean`：并发扣减余额不匹配时SQL使用非法哨兵值触发Vitess回滚，这是防并发设计而非脏数据，排障PRD需避免误清洗该哨兵(来源:TRD-2025-Q4-单库扣除异常,代码已验证MarketingBeanMapper.updateBatchMarketingBean,last_verified:2026-09-06)。
- [marketingbeans-R017] `ToolContronller.marketBeanMigrate`：手动迁移后门只迁startDbIndex对应单库，放量手册要求先白天验证8号库，再夜间交给03:00自动任务全量跑(来源:TRD-2026-H2-20-迁移放量手册,代码已验证ToolContronller.marketBeanMigrate,last_verified:2026-09-06)。
- [marketingbeans-R018] `MarketingBeanMigrateServiceImpl.migrateData`：13→12个月归档迁移需先写marketingbeanhis历史库再删主库，迁移期间按批次限流并允许急停(来源:TRD-2026-H2-20-迁移死锁分析,代码已验证MarketingBeanMigrateServiceImpl.migrateData,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次4-marketingbeans` |
