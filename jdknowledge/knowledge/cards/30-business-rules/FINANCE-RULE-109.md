---
schema_version: 1
id: FINANCE-RULE-109
type: business-rule
title: 积分兑京豆应急排查可先查来源积分余额，余额口径异常时不能直接补发京豆
domain: finance
tags:
- 积分兑京豆应急排查可先查来源积分余额
- 余额口径异常时不能直接补发京豆
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 积分兑京豆应急排查可先查来源积分余额，余额口径异常时不能直接补发京豆
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次5-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R016
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 32
  legacy_end_line: 32
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanTransFacadeImpl.balanceScore
  source: TRD-批次5
  repo: jingbean-core
  rule_type: rule
  trigger: TRD-批次5-jingbean-core
  conclusion: 积分兑京豆应急排查可先查来源积分余额，余额口径异常时不能直接补发京豆
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分兑京豆应急排查可先查来源积分余额，余额口径异常时不能直接补发京豆

## 定义
积分兑京豆应急排查可先查来源积分余额，余额口径异常时不能直接补发京豆

## 结构
- [jingbean-core-R016] `JingBeanTransFacadeImpl.balanceScore`:积分兑京豆应急排查可先查来源积分余额，余额口径异常时不能直接补发京豆(来源:TRD-2025-Q1-10-积分兑京豆应急预案,代码已验证JingBeanTransFacadeImpl.balanceScore,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次5-jingbean-core` |
