---
schema_version: 1
id: FINANCE-RULE-249
type: business-rule
title: 管理端保留JSF服务调用限流配置入口，POP切DUCC/监控治理类…
domain: finance
tags:
- 管理端保留JSF服务调用限流配置入口
- POP切DUCC/监控治理类需求需说明限流配置回滚路径
- POP商家
- 商家京豆
- 发放计划
- 商家账户
- 回收
- 充值
summary: 管理端保留JSF服务调用限流配置入口，POP切DUCC/监控治理类需求需说明限流配置回滚路径
confidence: tentative
source_refs:
- applications/pop-bean-man/system_facts/business-rules.md#TRD-批次4-pop-bean-man
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean-man-R010
  legacy_type: rule
  legacy_path: applications/pop-bean-man/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: JsfServerCallLimitController
  source: TRD-批次4
  repo: pop-bean-man
  rule_type: rule
  trigger: TRD-批次4-pop-bean-man
  conclusion: 管理端保留JSF服务调用限流配置入口，POP切DUCC/监控治理类需求需说明限流配置回滚路径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 管理端保留JSF服务调用限流配置入口，POP切DUCC/监控治理类…

## 定义
管理端保留JSF服务调用限流配置入口，POP切DUCC/监控治理类需求需说明限流配置回滚路径

## 结构
- [pop-bean-man-R010] `JsfServerCallLimitController`：管理端保留JSF服务调用限流配置入口，POP切DUCC/监控治理类需求需说明限流配置回滚路径(来源:TRD-2025-其他-pop监控治理,代码已验证JsfServerCallLimitController,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean-man/system_facts/business-rules.md#TRD-批次4-pop-bean-man` |
