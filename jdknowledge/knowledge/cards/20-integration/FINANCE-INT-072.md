---
schema_version: 1
id: FINANCE-INT-072
type: integration
title: marketingbeans · responsibilities…（4）
domain: finance
tags:
- responsibilities
- TRD-批次3-marketingbeans
- finance
- marketingbeans:responsibilities#TRD-批次3-marketingbeans
summary: '[TRD-批次3-marketingbeans] - TRD-2026-H2-18-退款退豆顺序优化明确本仓负责营销豆退款退还顺序，不改变下单抵扣“有效期短先用”规则。 - TRD-2026-H2-18-退款退豆顺序优化明确本仓负责A新版异步退豆、B新版异步退货冲正和预期计算三处一致性，不负责旧版异步外部逻辑。
  -…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/responsibilities.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: marketingbeans:responsibilities#TRD-批次3-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/responsibilities.md
  legacy_line: 22
  legacy_end_line: 30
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

# marketingbeans · responsibilities…（4）

## 定义
[TRD-批次3-marketingbeans] - TRD-2026-H2-18-退款退豆顺序优化明确本仓负责营销豆退款退还顺序，不改变下单抵扣“有效期短先用”规则。 - TRD-2026-H2-18-退款退豆顺序优化明确本仓负责A新版异步退豆、B新版异步退货冲正和预期计算三处一致性，不负责旧版异步外部逻辑。 -…

## 结构
#### [TRD-批次3-marketingbeans]

- TRD-2026-H2-18-退款退豆顺序优化明确本仓负责营销豆退款退还顺序，不改变下单抵扣“有效期短先用”规则。
- TRD-2026-H2-18-退款退豆顺序优化明确本仓负责A新版异步退豆、B新版异步退货冲正和预期计算三处一致性，不负责旧版异步外部逻辑。
- TRD-2025-Q2-4-取消订单虚拟资产退回明确本仓承担逆向过期流水查询与详情展示能力，对外服务只做查询不写账本。
- TRD-2026-H1-7-回滚接口新架构明确营销豆需要处理回滚文案、自定义参数填充、统计表唯一索引冲突和JSF线程池调整。
- TRD-2026-H2-8-core回滚故障复盘明确营销豆回滚任务卡单排查需输出事务状态，不应只看“查到扣减流水”。
- TRD-2025-Q2-14-B商场退款扣豆明确本仓不承接B商场扣豆主账本，只记录退款扣豆调用中锁等待与主动释放的协同风险。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/responsibilities.md#TRD-批次3-marketingbeans` |
