---
schema_version: 1
id: JOBS-RULE-081
type: business-rule
title: newsoa.jpos · business-rules · 代码…
domain: jobs
tags:
- business-rules
- 代码同步2026-11-newsoa.jpos
- jobs
- newsoa.jpos:business-rules#代码同步2026-11-newsoa.jpos
summary: '[代码同步2026-11-newsoa.jpos] - [newsoa.jpos-R012] JpeasTargetTaskServiceImpl.doJpeasTaskJob ：定向投放任务按活动维度加 Jimdb 分布式锁（key=target
  task lock key:{活动id}，持锁半小时过期兜底，处理完…'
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
  legacy_id: newsoa.jpos:business-rules#代码同步2026-11-newsoa.jpos
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 27
  legacy_end_line: 33
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newsoa.jpos
  rule_type: section
  trigger: 代码同步2026-11-newsoa.jpos
  conclusion: '[代码同步2026-11-newsoa.jpos] - [newsoa.jpos-R012] JpeasTargetTaskServiceImpl.doJpeasTaskJob ：定向投放任务按活动维度加 Jimdb
    分布式锁（key=target task lock key:{活动id}，持锁半小时过期兜底，处理完…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · business-rules · 代码…

## 定义
[代码同步2026-11-newsoa.jpos] - [newsoa.jpos-R012] JpeasTargetTaskServiceImpl.doJpeasTaskJob ：定向投放任务按活动维度加 Jimdb 分布式锁（key=target task lock key:{活动id}，持锁半小时过期兜底，处理完…

## 结构
#### [代码同步2026-11-newsoa.jpos]

- [newsoa.jpos-R012] `JpeasTargetTaskServiceImpl.doJpeasTaskJob`：定向投放任务按活动维度加 Jimdb 分布式锁（key=target_task_lock_key:{活动id}，持锁半小时过期兜底，处理完即释放），同一活动同一时刻只允许一台机器处理；多机部署下不能假设任务只会被单机执行，PRD 涉及定向投放批处理时需说明防重口径(last_verified:2026-11-02)。
- [newsoa.jpos-R013] `JpeasTartgetAccountTaskService.deductJpeas`：定向活动强制扣豆前先查询用户京豆账户余额，期望扣豆数超过余额时按实际余额扣除而非失败；扣豆任务涉及余额口径时需按"扣到零为止"而非"全额或失败"表述(last_verified:2026-11-02)。
- [newsoa.jpos-R014] `JpeasTartgetAccountTaskService.awardJpeas`：定向活动京豆发放/扣除的幂等唯一标识按"操作类型前缀+活动id+pin+业务单号bill1/bill2（存在时）"拼装，京豆台账以此作为幂等 key，同一标识只发放/扣除一次；活动允许 pin 重复时幂等粒度需带上业务单号，PRD 涉及重复发放诉求时以该标识口径为准；本次增量：保留存量 target_award_ 前缀规则，补充新批次：applyNo 非空时 SN=activityId_applyNo_pin，再按非空顺序追加 remark1/remark2，不带 target_award_ 前缀；空白后缀不拼接。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:03e8fcc332520563f7e4870f94e44233c4c57c82;代码证据:newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:309#JpeasTartgetAccountTaskService.buildTargetAwardSn,last_verified:2026-12-08)。
- [newsoa.jpos-R015] `JingBeanAllServiceImpl.jingBeanAward`：京豆发放/强制扣除遇到台账"重复赠送"响应（REPEAT/0004）时按成功处理，不触发失败重试与告警；PRD 中重复发扣场景的对账口径应把"重复请求"与"首次成功"同视为终态成功(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#代码同步2026-11-newsoa.jpos` |
