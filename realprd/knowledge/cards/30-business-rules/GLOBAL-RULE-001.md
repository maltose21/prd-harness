---
schema_version: 1
id: GLOBAL-RULE-001
type: business-rule
title: global · 系统定位
domain: global
tags:
- 系统定位
- global
- global:系统定位
summary: 系统定位 卡中台（virtual-card-sdk）是京东交易链路中的虚拟卡核心服务，统一管理和调度各类虚拟卡资产（京东E卡、品牌卡、超市卡、膨胀金、红包赠金等），为下单结算、充值履约、资金认领等场景提供标准化接口能力。核心能力：虚拟卡查询/选卡/用卡/回滚、混合结算、充值推荐与履约、跨境汇款自助认款。[来源:研发文…
confidence: tentative
source_refs:
- knowledge/core/global.md#系统定位
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:系统定位
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 6
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 系统定位
  conclusion: 系统定位 卡中台（virtual-card-sdk）是京东交易链路中的虚拟卡核心服务，统一管理和调度各类虚拟卡资产（京东E卡、品牌卡、超市卡、膨胀金、红包赠金等），为下单结算、充值履约、资金认领等场景提供标准化接口能力。核心能力：虚拟卡查询/选卡/用卡/回滚、混合结算、充值推荐与履约、跨境汇款自助认款。[来源:研发文…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 系统定位

## 定义
系统定位 卡中台（virtual-card-sdk）是京东交易链路中的虚拟卡核心服务，统一管理和调度各类虚拟卡资产（京东E卡、品牌卡、超市卡、膨胀金、红包赠金等），为下单结算、充值履约、资金认领等场景提供标准化接口能力。核心能力：虚拟卡查询/选卡/用卡/回滚、混合结算、充值推荐与履约、跨境汇款自助认款。[来源:研发文…

## 结构
#### 系统定位

卡中台（virtual-card-sdk）是京东交易链路中的虚拟卡核心服务，统一管理和调度各类虚拟卡资产（京东E卡、品牌卡、超市卡、膨胀金、红包赠金等），为下单结算、充值履约、资金认领等场景提供标准化接口能力。核心能力：虚拟卡查询/选卡/用卡/回滚、混合结算、充值推荐与履约、跨境汇款自助认款。[来源:研发文档 01-系统概览.md]

技术底座：JSF（hessian序列化）+ JMQ4 + Quartz 定时任务 + MySQL（分表200张，pin哈希取模）+ JimDB 缓存 + LAF 配置中心 + 双机房主备容灾（LF/HT/MJQ）。[来源:研发文档 01-系统概览.md]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#系统定位` |
