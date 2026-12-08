---
schema_version: 1
id: MALL-RULE-046
type: business-rule
title: fin-point-mall · common-risks · T…（2）
domain: mall
tags:
- common-risks
- TRD-批次6-fin-point-mall
- mall
- fin-point-mall:common-risks#TRD-批次6-fin-point-mall
summary: '[TRD-批次6-fin-point-mall] - TRD-2026-H1-18积分商城Jimdb数据倾斜通过JSF接口注册和DUCC配置 jimDB.max.scan.total.count 控制扫描上限；治理需求需同时写接口注册、扫描阈值和回滚观察，避免一次性大扫描放大倾斜(来源:TRD-2026-H1-18-…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/common-risks.md#TRD-批次6-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall:common-risks#TRD-批次6-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/common-risks.md
  legacy_line: 26
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: fin-point-mall
  rule_type: section
  trigger: TRD-批次6-fin-point-mall
  conclusion: '[TRD-批次6-fin-point-mall] - TRD-2026-H1-18积分商城Jimdb数据倾斜通过JSF接口注册和DUCC配置 jimDB.max.scan.total.count 控制扫描上限；治理需求需同时写接口注册、扫描阈值和回滚观察，避免一次性大扫描放大倾斜(来源:TRD-2026-H1-18-…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · common-risks · T…（2）

## 定义
[TRD-批次6-fin-point-mall] - TRD-2026-H1-18积分商城Jimdb数据倾斜通过JSF接口注册和DUCC配置 jimDB.max.scan.total.count 控制扫描上限；治理需求需同时写接口注册、扫描阈值和回滚观察，避免一次性大扫描放大倾斜(来源:TRD-2026-H1-18-…

## 结构
#### [TRD-批次6-fin-point-mall]

- TRD-2026-H1-18积分商城Jimdb数据倾斜通过JSF接口注册和DUCC配置`jimDB.max.scan.total.count`控制扫描上限；治理需求需同时写接口注册、扫描阈值和回滚观察，避免一次性大扫描放大倾斜(来源:TRD-2026-H1-18-Jimdb数据倾斜)。
- TRD-2026-H1-18永不过期兑换限制key清除针对“活动已结束但兑换限制key永不过期”场景；清理需求必须限定已结束活动、限制key和可回滚范围，不能全量删除活动限制缓存(来源:TRD-2026-H1-18-永不过期key清除)。
- TRD-2026-H1-26积分商城DongBoot升级故障复盘指向数据库网关故障；中间件升级后的兑换链路需保留数据库网关异常监控和降级方案(来源:TRD-2026-H1-26-dongboot升级故障复盘)。
- TRD-2026-H1-13引凤京豆改造要求fin-point-mall禁止引凤商品兑换；新商城侧若未同步禁止规则，会与sep入口产生兑换口径不一致(来源:TRD-2026-H1-13-引凤京豆改造)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/common-risks.md#TRD-批次6-fin-point-mall` |
