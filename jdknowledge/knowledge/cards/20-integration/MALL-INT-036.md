---
schema_version: 1
id: MALL-INT-036
type: integration
title: point-shop-sep · responsibilities…（4）
domain: mall
tags:
- responsibilities
- TRD-批次1-point-shop-sep
- mall
- point-shop-sep:responsibilities#TRD-批次1-point-shop-sep
summary: '[TRD-批次1-point-shop-sep] - 负责通兑平台积分兑换、兑换记录查询、用户积分余额查询和积分回滚（来源:TRD-2026-H2-3-汪贝古井贡酒迁移）。 - 负责外部积分供应商适配，按积分类型、站点、租户和业务组选择供应商实现（来源:TRD-2025-Q4-积分商城异业迁移新架构）。
  - 负责积分…'
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/responsibilities.md#TRD-批次1-point-shop-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: point-shop-sep:responsibilities#TRD-批次1-point-shop-sep
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/responsibilities.md
  legacy_line: 22
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: point-shop-sep
  upstream: point-shop-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep · responsibilities…（4）

## 定义
[TRD-批次1-point-shop-sep] - 负责通兑平台积分兑换、兑换记录查询、用户积分余额查询和积分回滚（来源:TRD-2026-H2-3-汪贝古井贡酒迁移）。 - 负责外部积分供应商适配，按积分类型、站点、租户和业务组选择供应商实现（来源:TRD-2025-Q4-积分商城异业迁移新架构）。 - 负责积分…

## 结构
#### [TRD-批次1-point-shop-sep]

- 负责通兑平台积分兑换、兑换记录查询、用户积分余额查询和积分回滚（来源:TRD-2026-H2-3-汪贝古井贡酒迁移）。
- 负责外部积分供应商适配，按积分类型、站点、租户和业务组选择供应商实现（来源:TRD-2025-Q4-积分商城异业迁移新架构）。
- 负责积分渠道、积分池和用户积分流水等账户侧数据能力，不负责商城活动商品配置页面（来源:TRD-2025-Q3-7-积分商城重构系分）。
- 对京豆商城/plus场景，本仓只作为被调用的积分/通兑能力提供方，不决定前端切量、自动下架或shop端配置（来源:TRD-2026-H1-19-前端切量;TRD-2026-H1-23-自动下架）。
- 对汪贝、古井贡酒迁移，本仓承担积分接口适配，fin-point-mall负责新架构兑换下单和订单状态（来源:TRD-2026-H2-3-汪贝古井贡酒迁移）。
- 对手机号相关能力，本仓仅提供查询/适配接口边界，手机号加密存储和订单展示由调用方系统事实继续约束（来源:TRD-2026-H2-15-异业手机号模式）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/responsibilities.md#TRD-批次1-point-shop-sep` |
