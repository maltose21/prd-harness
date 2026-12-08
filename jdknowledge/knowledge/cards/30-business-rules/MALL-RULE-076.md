---
schema_version: 1
id: MALL-RULE-076
type: business-rule
title: 积分扣减回滚按业务参数执行，迁移新架构时必须保留扣减失败/取消场景…
domain: mall
tags:
- 积分扣减回滚按业务参数执行
- 迁移新架构时必须保留扣减失败/取消场景的回滚路径
- 积分商城
- 兑换
- 通兑
- 库存
- 兑鸥
- 藏经阁
summary: 积分扣减回滚按业务参数执行，迁移新架构时必须保留扣减失败/取消场景的回滚路径
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/business-rules.md#TRD-批次1-point-shop-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep-R008
  legacy_type: rule
  legacy_path: applications/point-shop-sep/system_facts/business-rules.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_last_verified
  code_anchor: ScoreOperateRpcServiceImpl.rollBackScore
  source: TRD-批次1
  repo: point-shop-sep
  rule_type: rule
  trigger: TRD-批次1-point-shop-sep
  conclusion: 积分扣减回滚按业务参数执行，迁移新架构时必须保留扣减失败/取消场景的回滚路径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分扣减回滚按业务参数执行，迁移新架构时必须保留扣减失败/取消场景…

## 定义
积分扣减回滚按业务参数执行，迁移新架构时必须保留扣减失败/取消场景的回滚路径

## 结构
- [point-shop-sep-R008] `ScoreOperateRpcServiceImpl.rollBackScore`:积分扣减回滚按业务参数执行，迁移新架构时必须保留扣减失败/取消场景的回滚路径(来源:TRD-2026-H2-3-汪贝古井贡酒迁移,代码已验证ScoreOperateRpcServiceImpl.rollBackScore；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/business-rules.md#TRD-批次1-point-shop-sep` |
