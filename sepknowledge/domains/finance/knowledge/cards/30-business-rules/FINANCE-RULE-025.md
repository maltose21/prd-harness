---
schema_version: 1
id: FINANCE-RULE-025
type: business-rule
title: 兑换事务必须保证最终一致（Saga回滚）
domain: finance
tags:
- 兑换事务必须保证最终一致
- Saga回滚
- 防止积分扣了但商品没发放
- 或库存扣了但订单没创建
- finance
- SagaStateMachineFactory.buildSubmitSagaStateMachine
- finance-C2
summary: 兑换提交/取消通过 Saga 状态机编排（创建兑换单→扣库存缓存→扣限购次数→扣积分→添加促销token→发放权益→删除token→更新结果），任一步失败必须自动回滚已执行步骤；防止积分扣了但商品没发放，或库存扣了但订单没创建
confidence: tentative
source_refs:
- domains/finance/knowledge/constitution.md#constitution
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-C2
  legacy_type: principle
  legacy_path: domains/finance/knowledge/constitution.md
  legacy_line: 12
  legacy_end_line: 16
  last_verified_basis: legacy_last_verified
  code_anchor: SagaStateMachineFactory.buildSubmitSagaStateMachine
  rule_type: principle
  trigger: constitution
  conclusion: 兑换提交/取消通过 Saga 状态机编排（创建兑换单→扣库存缓存→扣限购次数→扣积分→添加促销token→发放权益→删除token→更新结果），任一步失败必须自动回滚已执行步骤；防止积分扣了但商品没发放，或库存扣了但订单没创建
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换事务必须保证最终一致（Saga回滚）

## 定义
兑换提交/取消通过 Saga 状态机编排（创建兑换单→扣库存缓存→扣限购次数→扣积分→添加促销token→发放权益→删除token→更新结果），任一步失败必须自动回滚已执行步骤；防止积分扣了但商品没发放，或库存扣了但订单没创建

## 结构
##### C2: 兑换事务必须保证最终一致（Saga回滚）
- **规则**：兑换提交/取消通过 Saga 状态机编排（创建兑换单→扣库存缓存→扣限购次数→扣积分→添加促销token→发放权益→删除token→更新结果），任一步失败必须自动回滚已执行步骤
- **Why**：防止积分扣了但商品没发放，或库存扣了但订单没创建
- **来源**：[from:fin-point-mall代码] SagaStateMachineFactory.buildSubmitSagaStateMachine

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/constitution.md#constitution` |
