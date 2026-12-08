---
schema_version: 1
id: SETTLEMENT-RULE-023
type: business-rule
title: settlement · 业务规则
domain: settlement
tags:
- 业务规则
- settlement
- settlement:业务规则
summary: 业务规则 1. 支持混合结算：一笔订单可同时使用多种虚拟资产——E卡、品类卡(超市卡等)、品牌卡(时尚卡等)、赠金、领货码、福利金、品牌饭卡、月卡权益 [来源:PM口述 2026-06-03 + core/settlement.md
  选卡试算涉及6种资产] 2. 本赠金抵扣优先级因卡类型而异 [来源:PM口述 202…
confidence: tentative
source_refs:
- knowledge/product-facts/settlement.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:业务规则
  legacy_type: section
  legacy_path: product-facts/settlement.md
  legacy_line: 12
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务规则
  conclusion: 业务规则 1. 支持混合结算：一笔订单可同时使用多种虚拟资产——E卡、品类卡(超市卡等)、品牌卡(时尚卡等)、赠金、领货码、福利金、品牌饭卡、月卡权益 [来源:PM口述 2026-06-03 + core/settlement.md
    选卡试算涉及6种资产] 2. 本赠金抵扣优先级因卡类型而异 [来源:PM口述 202…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 业务规则

## 定义
业务规则 1. 支持混合结算：一笔订单可同时使用多种虚拟资产——E卡、品类卡(超市卡等)、品牌卡(时尚卡等)、赠金、领货码、福利金、品牌饭卡、月卡权益 [来源:PM口述 2026-06-03 + core/settlement.md 选卡试算涉及6种资产] 2. 本赠金抵扣优先级因卡类型而异 [来源:PM口述 202…

## 结构
#### 业务规则

1. 支持混合结算：一笔订单可同时使用多种虚拟资产——E卡、品类卡(超市卡等)、品牌卡(时尚卡等)、赠金、领货码、福利金、品牌饭卡、月卡权益 [来源:PM口述 2026-06-03 + core/settlement.md 选卡试算涉及6种资产]
2. 本赠金抵扣优先级因卡类型而异 [来源:PM口述 2026-06-03]：
   - **超市卡**：先扣赠金，再扣本金
   - **品牌卡（健康品牌卡、时尚品牌卡/品牌购物卡）+ 品类卡（健康卡、家装卡、图书卡）**：本金赠金等比例使用
   - **E卡**：优先用赠卡（即赠送来源的E卡）
3. 等比例计算由礼品卡系统完成，卡中台只透传待支付金额、接收本金/赠金分摊结果，再分别调礼品卡系统扣本金、红包系统扣赠金 [来源:PM口述 2026-06-03]
4. 多卡扣减顺序由礼品卡系统决策，卡中台不做决策——用户可能选了福粒、购物卡、领货码、E卡（储值卡），卡中台透传给礼品卡系统 [来源:PM口述 2026-06-03]
5. 查卡时按卡类型分别走不同策略路由
6. 使用时支持单卡使用和批量使用两种模式
7. 下单前有独立的校验步骤

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/settlement.md#业务规则` |
