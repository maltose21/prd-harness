---
schema_version: 1
id: FINANCE-RULE-176
type: business-rule
title: marketingbeans · common-risks · T…（2）
domain: finance
tags:
- common-risks
- TRD-批次4-marketingbeans
- finance
- marketingbeans:common-risks#TRD-批次4-marketingbeans
summary: '[TRD-批次4-marketingbeans] - TRD-2025-Q1-04风险：扣豆接口慢SQL排查需拆开“插入营销豆任务表”和“用户统计死锁”，把两者混为同一根因会误导治理动作。 - TRD-2025-Q2-28风险：回滚PLUS积分Q2多文档主题重叠，若不按问题数据/系分优先去重，会重复建设扣除、回滚和过…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/common-risks.md#TRD-批次4-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:common-risks#TRD-批次4-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/common-risks.md
  legacy_line: 25
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次4-marketingbeans
  conclusion: '[TRD-批次4-marketingbeans] - TRD-2025-Q1-04风险：扣豆接口慢SQL排查需拆开“插入营销豆任务表”和“用户统计死锁”，把两者混为同一根因会误导治理动作。 - TRD-2025-Q2-28风险：回滚PLUS积分Q2多文档主题重叠，若不按问题数据/系分优先去重，会重复建设扣除、回滚和过…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · common-risks · T…（2）

## 定义
[TRD-批次4-marketingbeans] - TRD-2025-Q1-04风险：扣豆接口慢SQL排查需拆开“插入营销豆任务表”和“用户统计死锁”，把两者混为同一根因会误导治理动作。 - TRD-2025-Q2-28风险：回滚PLUS积分Q2多文档主题重叠，若不按问题数据/系分优先去重，会重复建设扣除、回滚和过…

## 结构
#### [TRD-批次4-marketingbeans]

- TRD-2025-Q1-04风险：扣豆接口慢SQL排查需拆开“插入营销豆任务表”和“用户统计死锁”，把两者混为同一根因会误导治理动作。
- TRD-2025-Q2-28风险：回滚PLUS积分Q2多文档主题重叠，若不按问题数据/系分优先去重，会重复建设扣除、回滚和过期提速规则。
- TRD-2025-Q4风险：单库扣除异常中的非法balance哨兵是防并发回滚手段，人工修复时若清理成0或正常余额可能绕过保护。
- TRD-2026-H2-20风险：迁移多线程并发删除同一批明细会触发InnoDB死锁，通常可自愈但会拖慢迁移并造成告警噪音。
- TRD-2026-H2-20风险：手动后门endDbIndex不生效，若误以为区间迁移会导致放量覆盖不足。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/common-risks.md#TRD-批次4-marketingbeans` |
