---
schema_version: 1
id: FINANCE-RULE-512
type: business-rule
title: factor-index · 库存（STK，积分商城核心资产★卡中…
domain: finance
tags:
- factor-index
- 库存（STK，积分商城核心资产★卡中台无
- finance
- finance:factor-index.md#库存（STK，积分商城核心资产★卡中台无）
summary: 库存（STK，积分商城核心资产★卡中台无）
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#库存（STK，积分商城核心资产★卡中台无）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#库存（STK，积分商城核心资产★卡中台无）
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 45
  legacy_end_line: 58
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 库存（STK，积分商城核心资产★卡中台无）
  conclusion: 库存（STK，积分商城核心资产★卡中台无）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 库存（STK，积分商城核心资产★卡中…

## 定义
库存（STK，积分商城核心资产★卡中台无）

## 结构
#### 库存（STK，积分商城核心资产★卡中台无）
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| STK1 预占vs实扣 | 提交预占/履约实扣/超时释放 | 🔴 | 消费写/状态流转 | 域 |
| STK2 扣减校验前置 | 库存≥兑换量,防超卖/为负(硬性) | 🔴 | 消费写 | 域 |
| STK3 归还触发源 | 取消/退单/超时/活动结束/换仓,去向可能分叉 | 🔴 | 状态流转 | 域 |
| STK4 活动周期库存 | 活动结束归还剩余非清零 | 🔴 | 状态流转 | 域 |
| STK5 缓存主库一致 | 同步时机/以主库为准/对账/同步失败 | 🔴 | 消费写 | 域 |
| STK6 超卖防护 | 并发扣减原子性 | 🔴 | 消费写 | 域 |
| STK7 为负兜底 | 检测/拦截/冲正/C端无货 | 🔴 | 消费写 | 域 |
| STK8 多维度库存 | SKU/SPU/活动/店铺/仓 维度;活动库存vs基础库存 | 🟡 | 消费写 | 域 |
| STK9 跨仓搬迁原子 | 先占新后放原防蒸发(改地址) | 🟢 | 改单 | 域 |
| STK10 存量脏数据修复 | bug治理上线前历史为负/清零校准 | 🟡 | bug治理 | 域 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#库存（STK，积分商城核心资产★卡中台无）` |
