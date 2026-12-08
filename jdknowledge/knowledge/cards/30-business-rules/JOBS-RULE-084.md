---
schema_version: 1
id: JOBS-RULE-084
type: business-rule
title: 保留存量 target award 前缀规则，补充新批次：appl…
domain: jobs
tags:
- 保留存量 target_award_ 前缀规则
- 补充新批次：applyNo 非空时 SN=activityId_applyNo_pin
- 再按非空顺序追加 remark1/remark2
- 定时任务
- job
- 补偿
- 回刷
- 重刷
summary: 定向活动京豆发放/扣除的幂等唯一标识按"操作类型前缀+活动id+pin+业务单号bill1/bill2（存在时）"拼装，京豆台账以此作为幂等 key，同一标识只发放/扣除一次；活动允许 pin 重复时幂等粒度需带上业务单号，PRD
  涉及重复发放诉求时以该标识口径为准；本次增量：保留存量 target award 前缀…
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/business-rules.md#代码同步2026-11-newsoa.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos-R014
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 31
  legacy_end_line: 31
  last_verified_basis: legacy_last_verified
  code_anchor: JpeasTartgetAccountTaskService.awardJpeas
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newsoa.jpos
  conclusion: 定向活动京豆发放/扣除的幂等唯一标识按"操作类型前缀+活动id+pin+业务单号bill1/bill2（存在时）"拼装，京豆台账以此作为幂等 key，同一标识只发放/扣除一次；活动允许 pin 重复时幂等粒度需带上业务单号，PRD
    涉及重复发放诉求时以该标识口径为准；本次增量：保留存量 target award 前缀…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 保留存量 target award 前缀规则，补充新批次：appl…

## 定义
定向活动京豆发放/扣除的幂等唯一标识按"操作类型前缀+活动id+pin+业务单号bill1/bill2（存在时）"拼装，京豆台账以此作为幂等 key，同一标识只发放/扣除一次；活动允许 pin 重复时幂等粒度需带上业务单号，PRD 涉及重复发放诉求时以该标识口径为准；本次增量：保留存量 target award 前缀…

## 结构
- [newsoa.jpos-R014] `JpeasTartgetAccountTaskService.awardJpeas`：定向活动京豆发放/扣除的幂等唯一标识按"操作类型前缀+活动id+pin+业务单号bill1/bill2（存在时）"拼装，京豆台账以此作为幂等 key，同一标识只发放/扣除一次；活动允许 pin 重复时幂等粒度需带上业务单号，PRD 涉及重复发放诉求时以该标识口径为准；本次增量：保留存量 target_award_ 前缀规则，补充新批次：applyNo 非空时 SN=activityId_applyNo_pin，再按非空顺序追加 remark1/remark2，不带 target_award_ 前缀；空白后缀不拼接。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:309#JpeasTartgetAccountTaskService.buildTargetAwardSn,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#代码同步2026-11-newsoa.jpos` |
