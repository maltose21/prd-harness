---
schema_version: 1
id: JOBS-RULE-031
type: business-rule
title: jingbean-data-work · business-rul…（3）
domain: jobs
tags:
- business-rules
- TRD-批次5-jingbean-data-work
- jobs
- jingbean-data-work:business-rules#TRD-批次5-jingbean-data-work
summary: '[TRD-批次5-jingbean-data-work] - [jingbean-data-work-R007] UserStatisticsRpcImpl.saveOrUpdateUserStatistics :统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更新而非重复新增(来源:TRD-2025…'
confidence: tentative
source_refs:
- applications/jingbean-data-work/system_facts/business-rules.md#TRD-批次5-jingbean-data-work
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-data-work:business-rules#TRD-批次5-jingbean-data-work
  legacy_type: section
  legacy_path: applications/jingbean-data-work/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-data-work
  rule_type: section
  trigger: TRD-批次5-jingbean-data-work
  conclusion: '[TRD-批次5-jingbean-data-work] - [jingbean-data-work-R007] UserStatisticsRpcImpl.saveOrUpdateUserStatistics :统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更新而非重复新增(来源:TRD-2025…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-data-work · business-rul…（3）

## 定义
[TRD-批次5-jingbean-data-work] - [jingbean-data-work-R007] UserStatisticsRpcImpl.saveOrUpdateUserStatistics :统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更新而非重复新增(来源:TRD-2025…

## 结构
#### [TRD-批次5-jingbean-data-work]

- [jingbean-data-work-R007] `UserStatisticsRpcImpl.saveOrUpdateUserStatistics`:统计上报支持保存或更新用户统计，domain类字段接入时应走幂等更新而非重复新增(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证UserStatisticsRpcImpl.saveOrUpdateUserStatistics,last_verified:2026-09-06)。
- [jingbean-data-work-R008] `IncomeExpendMqListener.handleMessageCommon`:收支统计依赖交易流水消息处理，KSA等跨站点消息需保留site、tenantId和pointsType后再汇总(来源:TRD-其他-KSA,代码已验证IncomeExpendMqListener.handleMessageCommon,last_verified:2026-09-06)。
- [jingbean-data-work-R009] `ReRunIncomeExpendMonthServiceImpl.handle`:月度收支支持回跑，Spark3.4升级或口径修正后需能按请求重算月统计(来源:TRD-2025-Q3-19-大数据升级,代码已验证ReRunIncomeExpendMonthServiceImpl.handle,last_verified:2026-09-06)。
- [jingbean-data-work-R010] `IncomeExpendMqListener.onMessage`:收支统计消费入口按MQ批量消息触发，domain字段扩展必须兼容批量反序列化和异常重投(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证IncomeExpendMqListener.onMessage,last_verified:2026-09-06)。
- [jingbean-data-work-R011] `IncomeExpendMqListener.checkFilterIncomeExpendMq`:统计消息进入处理前会做时间过滤，回跑或Spark升级时需明确过滤窗口以免漏算历史流水(来源:TRD-2025-Q3-19-大数据升级,代码已验证IncomeExpendMqListener.checkFilterIncomeExpendMq,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-data-work/system_facts/business-rules.md#TRD-批次5-jingbean-data-work` |
