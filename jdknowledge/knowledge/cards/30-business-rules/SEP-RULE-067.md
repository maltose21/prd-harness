---
schema_version: 1
id: SEP-RULE-067
type: business-rule
title: jd-sep · common-risks · TRD-批次6-j…
domain: sep
tags:
- common-risks
- TRD-批次6-jd-sep
- sep
- jd-sep:common-risks#TRD-批次6-jd-sep
summary: '[TRD-批次6-jd-sep] - TRD-2026-H1-13引凤商品禁止兑换同时落在sep-soa/sep-client和fin-point-mall；若只改一个入口，用户可能通过另一入口继续兑换引凤商品(来源:TRD-2026-H1-13-引凤京豆改造)。
  - TRD-2026-H1-26积分商城DongBo…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/common-risks.md#TRD-批次6-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep:common-risks#TRD-批次6-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/common-risks.md
  legacy_line: 32
  legacy_end_line: 37
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: jd-sep
  rule_type: section
  trigger: TRD-批次6-jd-sep
  conclusion: '[TRD-批次6-jd-sep] - TRD-2026-H1-13引凤商品禁止兑换同时落在sep-soa/sep-client和fin-point-mall；若只改一个入口，用户可能通过另一入口继续兑换引凤商品(来源:TRD-2026-H1-13-引凤京豆改造)。
    - TRD-2026-H1-26积分商城DongBo…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · common-risks · TRD-批次6-j…

## 定义
[TRD-批次6-jd-sep] - TRD-2026-H1-13引凤商品禁止兑换同时落在sep-soa/sep-client和fin-point-mall；若只改一个入口，用户可能通过另一入口继续兑换引凤商品(来源:TRD-2026-H1-13-引凤京豆改造)。 - TRD-2026-H1-26积分商城DongBo…

## 结构
#### [TRD-批次6-jd-sep]

- TRD-2026-H1-13引凤商品禁止兑换同时落在sep-soa/sep-client和fin-point-mall；若只改一个入口，用户可能通过另一入口继续兑换引凤商品(来源:TRD-2026-H1-13-引凤京豆改造)。
- TRD-2026-H1-26积分商城DongBoot升级后兑换与取消兑换接入BizLog；服务描述、幂等参数或同步/异步结果通知不清晰会造成调用方重复兑换、重复取消或误判成功(来源:TRD-2026-H1-26-积分商城DongBoot系分)。
- TRD-2026-H2-6 dongdal一键迁移暴露common.properties位置导致bean未注册、dongdal与druid/vtdriver/mysql-connector版本冲突、依赖文档缺失等问题；商城数据源升级需先完成依赖冲突清单(来源:TRD-2026-H2-6-dongdal一键迁移)。
- TRD-2025-Q4 ATP上线方案涉及sepsoa配置和接入指南；未定位到当前代码锚点，相关需求应按“接入治理风险”处理，不写成已落地业务能力(来源:TRD-2025-Q4-ATP上线方案,业务描述未代码确认)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/common-risks.md#TRD-批次6-jd-sep` |
