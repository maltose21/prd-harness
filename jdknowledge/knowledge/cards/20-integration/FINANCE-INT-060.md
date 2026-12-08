---
schema_version: 1
id: FINANCE-INT-060
type: integration
title: marketingbeans · capabilities · T…
domain: finance
tags:
- capabilities
- TRD-批次3-marketingbeans
- finance
- marketingbeans:capabilities#TRD-批次3-marketingbeans
summary: '[TRD-批次3-marketingbeans] - TRD-2026-H2-18-退款退豆顺序优化新增“有效期长先退”能力要求：实际退款、退货冲正、预期过期计算三条路径必须使用同一明细顺序。 - TRD-2025-Q2-4-取消订单虚拟资产退回补充逆向过期流水查询能力：对外可返回订单逆向中营销豆过期/即将过期明细，…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/capabilities.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:capabilities#TRD-批次3-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/capabilities.md
  legacy_line: 35
  legacy_end_line: 43
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: marketingbeans
  upstream: marketingbeans
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · capabilities · T…

## 定义
[TRD-批次3-marketingbeans] - TRD-2026-H2-18-退款退豆顺序优化新增“有效期长先退”能力要求：实际退款、退货冲正、预期过期计算三条路径必须使用同一明细顺序。 - TRD-2025-Q2-4-取消订单虚拟资产退回补充逆向过期流水查询能力：对外可返回订单逆向中营销豆过期/即将过期明细，…

## 结构
#### [TRD-批次3-marketingbeans]

- TRD-2026-H2-18-退款退豆顺序优化新增“有效期长先退”能力要求：实际退款、退货冲正、预期过期计算三条路径必须使用同一明细顺序。
- TRD-2025-Q2-4-取消订单虚拟资产退回补充逆向过期流水查询能力：对外可返回订单逆向中营销豆过期/即将过期明细，查询接口天然幂等。
- TRD-2026-H1-7-回滚接口新架构补充营销豆回滚适配能力：线程池、统计表唯一索引和回滚文案/自定义参数属于本仓改造范围。
- TRD-2026-H2-8-core回滚故障复盘补充回滚任务诊断能力：营销豆回滚卡单需能定位扣减流水、隐藏流水和事务提交状态。
- TRD-2025-Q2-14-B商场退款扣豆补充退款扣豆锁治理线索：固定锁等待从5秒应急优化为主动释放/缩短锁时间，避免接口无效等待。
- TRD-2026-H1-40-逆向退豆过期流水展示缺少有效正文，不能作为能力事实来源，仅保留为待复查资料。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/capabilities.md#TRD-批次3-marketingbeans` |
