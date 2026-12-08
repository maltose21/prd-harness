---
schema_version: 1
id: FINANCE-RULE-236
type: business-rule
title: 申请主记录在活动锁内短事务落库，名单在锁外按配置分批且每批校验写入…
domain: finance
tags:
- 申请主记录在活动锁内短事务落库
- 名单在锁外按配置分批且每批校验写入行数；名单或 JoySky 提交失败时批次置终止并逻辑删明细
- 审批不回退老 OA；流程实例号已有值则不重复发起。
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: 申请主记录在活动锁内短事务落库，名单在锁外按配置分批且每批校验写入行数；名单或 JoySky 提交失败时批次置终止并逻辑删明细，审批不回退老 OA；流程实例号已有值则不重复发起。
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/events.md#代码同步2026-12-08-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R032
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/events.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: TargetIssueApplyServiceImpl 落库与补偿
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-12-08-newadmin.jpos
  conclusion: 申请主记录在活动锁内短事务落库，名单在锁外按配置分批且每批校验写入行数；名单或 JoySky 提交失败时批次置终止并逻辑删明细，审批不回退老 OA；流程实例号已有值则不重复发起。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 申请主记录在活动锁内短事务落库，名单在锁外按配置分批且每批校验写入…

## 定义
申请主记录在活动锁内短事务落库，名单在锁外按配置分批且每批校验写入行数；名单或 JoySky 提交失败时批次置终止并逻辑删明细，审批不回退老 OA；流程实例号已有值则不重复发起。

## 结构
- [newadmin.jpos-R032] `TargetIssueApplyServiceImpl 落库与补偿`：申请主记录在活动锁内短事务落库，名单在锁外按配置分批且每批校验写入行数；名单或 JoySky 提交失败时批次置终止并逻辑删明细，审批不回退老 OA；流程实例号已有值则不重复发起。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:317#TargetIssueApplyServiceImpl 落库与补偿；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/common/joysky/impl/TargetIssueJoySkySubmitServiceImpl.java:470#TargetIssueJoySkySubmitServiceImpl.saveProcessInstanceId2Db,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/events.md#代码同步2026-12-08-newadmin.jpos` |
