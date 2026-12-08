---
schema_version: 1
id: SEP-INT-025
type: integration
title: jd-sep · responsibilities · TRD-批…
domain: sep
tags:
- responsibilities
- TRD-批次1-jd-sep
- sep
- jd-sep:responsibilities#TRD-批次1-jd-sep
summary: '[TRD-批次1-jd-sep] - 负责老积分商城活动、活动商品、租户和shop/man后台配置，不负责fin-point-mall新订单域的最终执行（来源:TRD-2026-H1-1-京豆商城设计）。 - 负责sepsoa取消兑换异步任务创建、taskData透传和上游生活服务包仅退积分诉求接入（来源:TRD-2…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/responsibilities.md#TRD-批次1-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jd-sep:responsibilities#TRD-批次1-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/responsibilities.md
  legacy_line: 22
  legacy_end_line: 30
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

# jd-sep · responsibilities · TRD-批…

## 定义
[TRD-批次1-jd-sep] - 负责老积分商城活动、活动商品、租户和shop/man后台配置，不负责fin-point-mall新订单域的最终执行（来源:TRD-2026-H1-1-京豆商城设计）。 - 负责sepsoa取消兑换异步任务创建、taskData透传和上游生活服务包仅退积分诉求接入（来源:TRD-2…

## 结构
#### [TRD-批次1-jd-sep]

- 负责老积分商城活动、活动商品、租户和shop/man后台配置，不负责fin-point-mall新订单域的最终执行（来源:TRD-2026-H1-1-京豆商城设计）。
- 负责sepsoa取消兑换异步任务创建、taskData透传和上游生活服务包仅退积分诉求接入（来源:TRD-2026-H1-5-取消兑换回滚标识）。
- 负责前端切量的client接口与DUCC配置读取，返回页面级命中结果而非直接改前端页面逻辑（来源:TRD-2026-H1-19-前端切量）。
- 负责老架构库存验资、活动商品库存配置和PLUS大促库存任务的后台/服务侧承接（来源:TRD-2025-Q3-17-ERP订单校验库存;TRD-2025-Q2-21-plus大促库存）。
- 负责老商城plus权益包、1.8plus和plus配置简化的后台配置/接口替换，不负责plus外部权益系统的最终资格生产（来源:TRD-2025-Q2-18-Plus用分溯源;TRD-2025-Q4-1_8plus需求）。
- 与fin-point-mall联动时，jd-sep侧负责配置、任务和适配层，新架构兑换执行和订单物流隐私字段由fin-point-mall承接（来源:TRD-2026-H2-15-异业手机号模式）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/responsibilities.md#TRD-批次1-jd-sep` |
