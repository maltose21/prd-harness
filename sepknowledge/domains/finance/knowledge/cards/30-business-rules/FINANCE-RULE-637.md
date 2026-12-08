---
schema_version: 1
id: FINANCE-RULE-637
type: business-rule
title: STK3 归还/释放触发源（多源去向可能分叉）
domain: finance
tags:
- STK3
- 归还
- 释放触发源
- 多源去向可能分叉
- 哪些事件触发归还
- 取消兑换
- 退单
- finance
summary: 哪些事件触发归还——取消兑换、退单、支付超时预占释放、 活动结束 、 换仓释放 ？ 每种归还的目标库存可能不同 （预占超时→可售库存；活动结束→基础库存；退单→活动库存）——同一商品多触发源的归还去向是否分别明确？归还量是否一致？
  ⚠️ 归还前先判库存语义：名额型库存（卖N件，取消该归还）vs 物理产能型库存（门店每…
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-STK3
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 212
  legacy_end_line: 212
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 库存类因子（STK）★积分商城核心资产，卡中台框架无此族★
  conclusion: 哪些事件触发归还——取消兑换、退单、支付超时预占释放、 活动结束 、 换仓释放 ？ 每种归还的目标库存可能不同 （预占超时→可售库存；活动结束→基础库存；退单→活动库存）——同一商品多触发源的归还去向是否分别明确？归还量是否一致？
    ⚠️ 归还前先判库存语义：名额型库存（卖N件，取消该归还）vs 物理产能型库存（门店每…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# STK3 归还/释放触发源（多源去向可能分叉）

## 定义
哪些事件触发归还——取消兑换、退单、支付超时预占释放、 活动结束 、 换仓释放 ？ 每种归还的目标库存可能不同 （预占超时→可售库存；活动结束→基础库存；退单→活动库存）——同一商品多触发源的归还去向是否分别明确？归还量是否一致？ ⚠️ 归还前先判库存语义：名额型库存（卖N件，取消该归还）vs 物理产能型库存（门店每…

## 结构
| STK3 | 归还/释放触发源（多源去向可能分叉）| 哪些事件触发归还——取消兑换、退单、支付超时预占释放、**活动结束**、**换仓释放**？**每种归还的目标库存可能不同**（预占超时→可售库存；活动结束→基础库存；退单→活动库存）——同一商品多触发源的归还去向是否分别明确？归还量是否一致？**⚠️ 归还前先判库存语义：名额型库存（卖N件，取消该归还）vs 物理产能型库存（门店每日限量履约，如洗车/家政，退回反而累加当日新增→超出运载能力）——产能型可能"取消不补"，归还与否应可配置，别默认归还** | 漏归还/错归还/归还到错误库存池/产能型误归还致超接单 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#库存类因子（STK）★积分商城核心资产，卡中台框架无此族★` |
