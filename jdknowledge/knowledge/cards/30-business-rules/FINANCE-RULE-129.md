---
schema_version: 1
id: FINANCE-RULE-129
type: business-rule
title: marketingbeans · business-rules ·…
domain: finance
tags:
- business-rules
- 业务规则要点
- finance
- marketingbeans:business-rules#业务规则要点
summary: 业务规则要点 - [marketingbeans-R001] SingleMarketingConsumeRollbackAdapter.singleMarketingRollbackConsumeTaskHandle ：单用户营销豆消费回滚走异步任务处理，PRD
  不能假设提交后同步完成(last verified:…
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: marketingbeans
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [marketingbeans-R001] SingleMarketingConsumeRollbackAdapter.singleMarketingRollbackConsumeTaskHandle
    ：单用户营销豆消费回滚走异步任务处理，PRD 不能假设提交后同步完成(last verified:…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · business-rules ·…

## 定义
业务规则要点 - [marketingbeans-R001] SingleMarketingConsumeRollbackAdapter.singleMarketingRollbackConsumeTaskHandle ：单用户营销豆消费回滚走异步任务处理，PRD 不能假设提交后同步完成(last verified:…

## 结构
#### 业务规则要点

- [marketingbeans-R001] `SingleMarketingConsumeRollbackAdapter.singleMarketingRollbackConsumeTaskHandle`：单用户营销豆消费回滚走异步任务处理，PRD 不能假设提交后同步完成(last_verified:2026-11-02)。
- [marketingbeans-R002] `SingleMarketingConsumeRollbackNewServiceImpl.buildMarketingRollbackConsumeTaskVo`：回滚任务会记录营销活动退款/退货上下文，逆向需求必须保留原活动和原交易信息(last_verified:2026-11-02)。
- [marketingbeans-R003] `SingleMarketingConsumeRollbackNewServiceImpl.doMarketingRollbackConsumeTaskLastBatch`：最后一批处理包含过期、余额更新和缓存删除，批处理需求要写重试和最终一致性(last_verified:2026-11-02)。
- [marketingbeans-R004] `SingleMarketingConsumeRollbackNewServiceImpl.buildExpiredTransactionDetail`：已过期营销豆在回滚时会构造过期交易详情，不能简单按全额退回可用余额(last_verified:2026-11-02)。
- [marketingbeans-R005] `JposExpireRpcServiceImpl.queryCommonPointsExpire`：普通豆过期查询经专门适配转换请求参数，营销豆系统会调用过期服务但不等于普通豆账本(last_verified:2026-11-02)。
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
