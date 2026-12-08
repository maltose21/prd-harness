---
schema_version: 1
id: SETTLEMENT-RULE-024
type: business-rule
title: settlement · 业务流程
domain: settlement
tags:
- 业务流程
- settlement
- settlement:业务流程
summary: 业务流程 正向主流程 ：结算页加载 → 查可用卡列表 → 用户勾选 → 试算抵扣金额 → 提交订单 → 扣减余额 → 完成 正向调用链 ：结算中台 → 卡中台 → 礼品卡系统（计算分摊+扣本金）/ 红包系统（扣赠金）/ E卡系统（扣E卡/赠卡）[来源:PM口述
  2026-06-03] 回滚（仅限提单过程中） ：提单时…
confidence: tentative
source_refs:
- knowledge/product-facts/settlement.md#业务流程
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:业务流程
  legacy_type: section
  legacy_path: product-facts/settlement.md
  legacy_line: 25
  legacy_end_line: 34
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务流程
  conclusion: 业务流程 正向主流程 ：结算页加载 → 查可用卡列表 → 用户勾选 → 试算抵扣金额 → 提交订单 → 扣减余额 → 完成 正向调用链 ：结算中台 → 卡中台 → 礼品卡系统（计算分摊+扣本金）/ 红包系统（扣赠金）/
    E卡系统（扣E卡/赠卡）[来源:PM口述 2026-06-03] 回滚（仅限提单过程中） ：提单时…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 业务流程

## 定义
业务流程 正向主流程 ：结算页加载 → 查可用卡列表 → 用户勾选 → 试算抵扣金额 → 提交订单 → 扣减余额 → 完成 正向调用链 ：结算中台 → 卡中台 → 礼品卡系统（计算分摊+扣本金）/ 红包系统（扣赠金）/ E卡系统（扣E卡/赠卡）[来源:PM口述 2026-06-03] 回滚（仅限提单过程中） ：提单时…

## 结构
#### 业务流程

**正向主流程**：结算页加载 → 查可用卡列表 → 用户勾选 → 试算抵扣金额 → 提交订单 → 扣减余额 → 完成

**正向调用链**：结算中台 → 卡中台 → 礼品卡系统（计算分摊+扣本金）/ 红包系统（扣赠金）/ E卡系统（扣E卡/赠卡）[来源:PM口述 2026-06-03]

**回滚（仅限提单过程中）**：提单时某资产扣减失败 → 卡中台同步回滚已扣的其他资产 → 部分回滚失败则返回结算"部分失败" → 结算通过 MQ 异步补偿 [来源:PM口述 2026-06-03]

**逆向退款（订单取消）**：不经过结算中台和卡中台，由退款系统（聚宝盆）直接与底层资产系统交互 [来源:PM口述 2026-06-03]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/settlement.md#业务流程` |
