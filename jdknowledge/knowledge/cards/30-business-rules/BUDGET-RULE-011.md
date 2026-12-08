---
schema_version: 1
id: BUDGET-RULE-011
type: business-rule
title: 活动余额低于阈值时需通知关注人ERP，库存清单或订单迁移影响预算余…
domain: budget
tags:
- 活动余额低于阈值时需通知关注人ERP
- 库存清单或订单迁移影响预算余额时必须保留预警口径
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
- 预算审批
summary: 活动余额低于阈值时需通知关注人ERP，库存清单或订单迁移影响预算余额时必须保留预警口径
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/business-rules.md#TRD-批次4-jingbean_erp
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean_erp-R008
  legacy_type: rule
  legacy_path: applications/jingbean_erp/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityAlarmServiceImpl.sendEmail
  source: TRD-批次4
  repo: jingbean_erp
  rule_type: rule
  trigger: TRD-批次4-jingbean_erp
  conclusion: 活动余额低于阈值时需通知关注人ERP，库存清单或订单迁移影响预算余额时必须保留预警口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动余额低于阈值时需通知关注人ERP，库存清单或订单迁移影响预算余…

## 定义
活动余额低于阈值时需通知关注人ERP，库存清单或订单迁移影响预算余额时必须保留预警口径

## 结构
- [jingbean_erp-R008] `ActivityAlarmServiceImpl.sendEmail`：活动余额低于阈值时需通知关注人ERP，库存清单或订单迁移影响预算余额时必须保留预警口径(来源:TRD-2026-H1-28-库存清单合并,代码已验证ActivityAlarmServiceImpl.sendEmail,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/business-rules.md#TRD-批次4-jingbean_erp` |
