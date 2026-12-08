---
schema_version: 1
id: FINANCE-RULE-175
type: business-rule
title: marketingbeans · common-risks · T…
domain: finance
tags:
- common-risks
- TRD-批次3-marketingbeans
- finance
- marketingbeans:common-risks#TRD-批次3-marketingbeans
summary: '[TRD-批次3-marketingbeans] - TRD-2026-H2-18-退款退豆顺序优化：若只改Java页内排序而不改SQL，跨分页/多批binlake会破坏全局“有效期长先退”顺序。 - TRD-2026-H2-18-退款退豆顺序优化：
  end time 若存在空值，排序结果会不稳定；TRD声明线上无n…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/common-risks.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:common-risks#TRD-批次3-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/common-risks.md
  legacy_line: 16
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次3-marketingbeans
  conclusion: '[TRD-批次3-marketingbeans] - TRD-2026-H2-18-退款退豆顺序优化：若只改Java页内排序而不改SQL，跨分页/多批binlake会破坏全局“有效期长先退”顺序。 - TRD-2026-H2-18-退款退豆顺序优化：
    end time 若存在空值，排序结果会不稳定；TRD声明线上无n…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · common-risks · T…

## 定义
[TRD-批次3-marketingbeans] - TRD-2026-H2-18-退款退豆顺序优化：若只改Java页内排序而不改SQL，跨分页/多批binlake会破坏全局“有效期长先退”顺序。 - TRD-2026-H2-18-退款退豆顺序优化： end time 若存在空值，排序结果会不稳定；TRD声明线上无n…

## 结构
#### [TRD-批次3-marketingbeans]

- TRD-2026-H2-18-退款退豆顺序优化：若只改Java页内排序而不改SQL，跨分页/多批binlake会破坏全局“有效期长先退”顺序。
- TRD-2026-H2-18-退款退豆顺序优化：`end_time`若存在空值，排序结果会不稳定；TRD声明线上无null，但编码/回归需用SQL核验。
- TRD-2026-H2-18-退款退豆顺序优化：不加灰度开关意味着无法按pin回滚，新旧在途任务需接受各自逻辑执行完成。
- TRD-2025-Q2-4-取消订单虚拟资产退回：逆向过期流水查询接口是查询能力，若被上游当成写操作补偿会造成账实不一致。
- TRD-2026-H1-7-回滚接口新架构：统计表唯一索引冲突会影响回滚统计落表，需在发布前压测并保留回滚镜像。
- TRD-2026-H2-21-逆向任务阻塞排查：当前导出正文混入无关推卡PRD，不能把该文件内容直接写入营销豆事实。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/common-risks.md#TRD-批次3-marketingbeans` |
