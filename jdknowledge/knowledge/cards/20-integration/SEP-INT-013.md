---
schema_version: 1
id: SEP-INT-013
type: integration
title: jd-sep · capabilities · TRD-批次1-j…
domain: sep
tags:
- capabilities
- TRD-批次1-jd-sep
- sep
- jd-sep:capabilities#TRD-批次1-jd-sep
summary: '[TRD-批次1-jd-sep] - TRD-2026-H1-1：提供活动商品批量提报、成本分摊字段落库、缓存同步和每日兑换时间段配置能力。 - TRD-2026-H1-5：提供sepsoa取消兑换任务编排，向fin-point-mall透传
  rollbackType 并保存到taskData。 - TRD-2026…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/capabilities.md#TRD-批次1-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jd-sep:capabilities#TRD-批次1-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/capabilities.md
  legacy_line: 34
  legacy_end_line: 43
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · capabilities · TRD-批次1-j…

## 定义
[TRD-批次1-jd-sep] - TRD-2026-H1-1：提供活动商品批量提报、成本分摊字段落库、缓存同步和每日兑换时间段配置能力。 - TRD-2026-H1-5：提供sepsoa取消兑换任务编排，向fin-point-mall透传 rollbackType 并保存到taskData。 - TRD-2026…

## 结构
#### [TRD-批次1-jd-sep]

- TRD-2026-H1-1：提供活动商品批量提报、成本分摊字段落库、缓存同步和每日兑换时间段配置能力。
- TRD-2026-H1-5：提供sepsoa取消兑换任务编排，向fin-point-mall透传`rollbackType`并保存到taskData。
- TRD-2026-H1-19：提供积分商城client前端切量接口，按网关解析pin和DUCC比例返回命中结果。
- TRD-2026-H1-23：提供自动下架回调与日志监控承接，和fin-point-mall按发布顺序灰度。
- TRD-2025-Q3-17：提供ERP库存验资服务依赖配置与兑换前有货校验（代码已验证AreaValidateServiceImpl）。
- TRD-2025-Q2-21：提供PLUS大促活动商品动态定时新增库存/活动商品配置承接（代码已验证ActivityController.doBatchAddActivityWare）。
- TRD-2025-Q4-1_8plus：提供plus权益取消资格、车辆校验调整和plus券包是否可取消RPC替换的老商城适配能力。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/capabilities.md#TRD-批次1-jd-sep` |
