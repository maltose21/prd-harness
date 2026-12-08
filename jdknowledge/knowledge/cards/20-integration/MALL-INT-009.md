---
schema_version: 1
id: MALL-INT-009
type: integration
title: fin-point-mall · events · TRD-批次1…
domain: mall
tags:
- events
- TRD-批次1-fin-point-mall
- mall
- fin-point-mall:events#TRD-批次1-fin-point-mall
summary: '[TRD-批次1-fin-point-mall] - TRD-2026-H1-5：取消兑换失败重试次数大于等于1次触发UMP报警，监控取消兑换JSF调用量、成功率和耗时。 - TRD-2026-H1-23：自动下架联动中本仓关注提单JSF监控和错误日志关键词“自动下架商品异常”。
  - TRD-2026-H2-15：…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/events.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: fin-point-mall:events#TRD-批次1-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/events.md
  legacy_line: 12
  legacy_end_line: 20
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: fin-point-mall
  upstream: fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · events · TRD-批次1…

## 定义
[TRD-批次1-fin-point-mall] - TRD-2026-H1-5：取消兑换失败重试次数大于等于1次触发UMP报警，监控取消兑换JSF调用量、成功率和耗时。 - TRD-2026-H1-23：自动下架联动中本仓关注提单JSF监控和错误日志关键词“自动下架商品异常”。 - TRD-2026-H2-15：…

## 结构
#### [TRD-批次1-fin-point-mall]

- TRD-2026-H1-5：取消兑换失败重试次数大于等于1次触发UMP报警，监控取消兑换JSF调用量、成功率和耗时。
- TRD-2026-H1-23：自动下架联动中本仓关注提单JSF监控和错误日志关键词“自动下架商品异常”。
- TRD-2026-H2-15：`WareTableSyncCacheHandler`通过MySQL binlog触发MQ消费，同步`se_ware_custom`相关缓存和ES。
- TRD-2026-H2-7：地址加密历史刷数通过后门接口分页触发，配套明密文比对任务输出异常数据。
- TRD-2026-H2-3：汪贝/古井贡酒迁移依赖老积分商城MQ初始化店铺类目缓存后再走新架构兑换。
- TRD-2025-Q4-更新库存幂等：库存更新幂等修复要求库存变更/回滚事件能按幂等键识别重复请求（代码已验证StockSliceRepositoryImpl）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/events.md#TRD-批次1-fin-point-mall` |
