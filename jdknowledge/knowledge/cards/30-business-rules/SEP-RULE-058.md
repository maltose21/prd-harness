---
schema_version: 1
id: SEP-RULE-058
type: business-rule
title: 定时追加库存支持单条失败重试：仅 Fail→Processing…
domain: sep
tags:
- 定时追加库存支持单条失败重试：仅 Fail→Processing 的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false；异常或商品/活动不满足时回写 Fail、actualStock=0 和最新原因
- 避免停留 Processing。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 定时追加库存支持单条失败重试：仅 Fail→Processing 的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false；异常或商品/活动不满足时回写 Fail、actualStock=0 和最新原因，避免停留
  Processing。
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-12-08-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R040
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 62
  legacy_end_line: 62
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareInventoryServiceImpl.retryStockJob
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-12-08-jd-sep
  conclusion: 定时追加库存支持单条失败重试：仅 Fail→Processing 的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false；异常或商品/活动不满足时回写 Fail、actualStock=0 和最新原因，避免停留
    Processing。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定时追加库存支持单条失败重试：仅 Fail→Processing…

## 定义
定时追加库存支持单条失败重试：仅 Fail→Processing 的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false；异常或商品/活动不满足时回写 Fail、actualStock=0 和最新原因，避免停留 Processing。

## 结构
- [jd-sep-R040] `ActivityWareInventoryServiceImpl.retryStockJob`：定时追加库存支持单条失败重试：仅 Fail→Processing 的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false；异常或商品/活动不满足时回写 Fail、actualStock=0 和最新原因，避免停留 Processing。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareInventoryServiceImpl.java:114#ActivityWareInventoryServiceImpl.retryStockJob；jd-sep:jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:238#ActivitySupplementRecordMapper.claimForRetry,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-12-08-jd-sep` |
