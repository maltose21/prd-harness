---
schema_version: 1
id: SEP-INT-021
type: integration
title: jd-sep · events · 代码同步2026-12-08-…
domain: sep
tags:
- events
- 代码同步2026-12-08-jd-sep
- sep
- jd-sep:events#代码同步2026-12-08-jd-sep
summary: '[代码同步2026-12-08-jd-sep] - [jd-sep-R041] ActivityWareEsSyncHandler.onMessage ：活动商品 ES 同步按 activityId+wareBusinessId+yn
  在一批消息内保留最后一条；保存采用 retryOnConflict=10、dete…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/events.md#代码同步2026-12-08-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jd-sep:events#代码同步2026-12-08-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/events.md
  legacy_line: 27
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · events · 代码同步2026-12-08-…

## 定义
[代码同步2026-12-08-jd-sep] - [jd-sep-R041] ActivityWareEsSyncHandler.onMessage ：活动商品 ES 同步按 activityId+wareBusinessId+yn 在一批消息内保留最后一条；保存采用 retryOnConflict=10、dete…

## 结构
#### [代码同步2026-12-08-jd-sep]

- [jd-sep-R041] `ActivityWareEsSyncHandler.onMessage`：活动商品 ES 同步按 activityId+wareBusinessId+yn 在一批消息内保留最后一条；保存采用 retryOnConflict=10、detectNoop=true，版本冲突按幂等成功返回且不阻塞消费。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-mq/src/main/java/com/jd/sep/mq/handler/ActivityWareEsSyncHandler.java:48#ActivityWareEsSyncHandler.onMessage；jd-sep:jd-sep-es/src/main/java/com/jd/sep/es/service/impl/ActivityWareEsServiceImpl.java:396#ActivityWareEsServiceImpl.saveOrUpdate,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/events.md#代码同步2026-12-08-jd-sep` |
