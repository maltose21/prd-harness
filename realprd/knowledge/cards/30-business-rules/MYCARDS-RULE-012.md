---
schema_version: 1
id: MYCARDS-RULE-012
type: business-rule
title: my-cards · 业务规则
domain: my-cards
tags:
- 业务规则
- my-cards
- my-cards:业务规则
summary: 业务规则 1. 汇总信息按子类型分组返回（E卡、各品类卡分别计数和求和） 2. 支持查当前可用卡和历史卡（已过期/不可用）两种列表 3. 卡详情包含余额明细和交易流水 4. 充值入口：查询可充值档位 → 提交充值 → 跳转支付
  5. 膨胀金转充：签署用户协议后，膨胀金可转为礼品卡/购物卡 6. 充值订单查询支持按类型…
confidence: tentative
source_refs:
- knowledge/product-facts/my-cards.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:业务规则
  legacy_type: section
  legacy_path: product-facts/my-cards.md
  legacy_line: 11
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务规则
  conclusion: 业务规则 1. 汇总信息按子类型分组返回（E卡、各品类卡分别计数和求和） 2. 支持查当前可用卡和历史卡（已过期/不可用）两种列表 3. 卡详情包含余额明细和交易流水 4. 充值入口：查询可充值档位 → 提交充值 →
    跳转支付 5. 膨胀金转充：签署用户协议后，膨胀金可转为礼品卡/购物卡 6. 充值订单查询支持按类型…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 业务规则

## 定义
业务规则 1. 汇总信息按子类型分组返回（E卡、各品类卡分别计数和求和） 2. 支持查当前可用卡和历史卡（已过期/不可用）两种列表 3. 卡详情包含余额明细和交易流水 4. 充值入口：查询可充值档位 → 提交充值 → 跳转支付 5. 膨胀金转充：签署用户协议后，膨胀金可转为礼品卡/购物卡 6. 充值订单查询支持按类型…

## 结构
#### 业务规则

1. 汇总信息按子类型分组返回（E卡、各品类卡分别计数和求和）
2. 支持查当前可用卡和历史卡（已过期/不可用）两种列表
3. 卡详情包含余额明细和交易流水
4. 充值入口：查询可充值档位 → 提交充值 → 跳转支付
5. 膨胀金转充：签署用户协议后，膨胀金可转为礼品卡/购物卡
6. 充值订单查询支持按类型过滤
7. App端通过独立网关适配同样的能力
8. App端额外支持：验证客户身份、快速开通品牌卡
9. 赠金以列表形式下发，每一笔赠金都返回有效期 [来源:对话摘录 2026-06-09 单晓瑞]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/my-cards.md#业务规则` |
