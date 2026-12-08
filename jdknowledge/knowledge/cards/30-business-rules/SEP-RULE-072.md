---
schema_version: 1
id: SEP-RULE-072
type: business-rule
title: 活动商品 ES 同步按 activityId+wareBusine…
domain: sep
tags:
- 活动商品 ES 同步按 activityId+wareBusinessId+yn 在一批消息内保留最后一条；保存采用 retryOnConflict=10、detectNoop=true
- 版本冲突按幂等成功返回且不阻塞消费。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 活动商品 ES 同步按 activityId+wareBusinessId+yn 在一批消息内保留最后一条；保存采用 retryOnConflict=10、detectNoop=true，版本冲突按幂等成功返回且不阻塞消费。
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/events.md#代码同步2026-12-08-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R041
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/events.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareEsSyncHandler.onMessage
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-12-08-jd-sep
  conclusion: 活动商品 ES 同步按 activityId+wareBusinessId+yn 在一批消息内保留最后一条；保存采用 retryOnConflict=10、detectNoop=true，版本冲突按幂等成功返回且不阻塞消费。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动商品 ES 同步按 activityId+wareBusine…

## 定义
活动商品 ES 同步按 activityId+wareBusinessId+yn 在一批消息内保留最后一条；保存采用 retryOnConflict=10、detectNoop=true，版本冲突按幂等成功返回且不阻塞消费。

## 结构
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
