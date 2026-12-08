---
schema_version: 1
id: BUDGET-RULE-001
type: business-rule
title: jingbean erp · business-rules · 业…
domain: budget
tags:
- business-rules
- 业务规则要点
- budget
- jingbean_erp:business-rules#业务规则要点
summary: 业务规则要点 - [jingbean erp-R001] JingbeanServiceImpl.createActivity ：财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料(last verified:2026-11-02)。
  - [jingbean erp-R002] JingbeanServi…
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean_erp:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jingbean_erp/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean_erp
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jingbean erp-R001] JingbeanServiceImpl.createActivity ：财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料(last verified:2026-11-02)。
    - [jingbean erp-R002] JingbeanServi…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean erp · business-rules · 业…

## 定义
业务规则要点 - [jingbean erp-R001] JingbeanServiceImpl.createActivity ：财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料(last verified:2026-11-02)。 - [jingbean erp-R002] JingbeanServi…

## 结构
#### 业务规则要点

- [jingbean_erp-R001] `JingbeanServiceImpl.createActivity`：财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料(last_verified:2026-11-02)。
- [jingbean_erp-R002] `JingbeanServiceImpl.queryBusinessAccounts`：业务账户可查询，涉及预算/豆池需求需先查账户(last_verified:2026-11-02)。
- [jingbean_erp-R003] `JingbeanServiceImpl.createCallerManage`：调用方管理是独立配置，新系统接入需要先建调用方(last_verified:2026-11-02)。
- [jingbean_erp-R004] `JingbeanServiceImpl.createCallerBusiness`：调用方与业务关系需要单独创建，不能只开通调用方(last_verified:2026-11-02)。
- [jingbean_erp-R005] `JingbeanServiceImpl.sendPoolCompareMessage`：豆池余额比对通过消息触发，余额差异处理是异步链路(last_verified:2026-11-02)。
- [jingbean_erp-R006] `PoolBalanceCacheServiceImpl.checkDecrPoolBalanceParameters`：扣减豆池缓存前校验参数，预算扣减需求需带完整业务和金额信息(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/business-rules.md#业务规则要点` |
