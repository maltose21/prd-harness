---
schema_version: 1
id: FINANCE-RULE-691
type: business-rule
title: thinking-model-grading · STK 库存治理…
domain: finance
tags:
- thinking-model-grading
- STK 库存治理（消费写/状态流转类，涉
- finance
- finance:thinking-model-grading.md#STK 库存治理（消费写/状态流转类，涉库存）★积分商城核心★
summary: STK 库存治理（消费写/状态流转类，涉库存）★积分商城核心★
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#STK 库存治理（消费写/状态流转类，涉库存）★积分商城核心★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#STK 库存治理（消费写/状态流转类，涉库存）★积分商城核心★
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 170
  legacy_end_line: 177
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: STK 库存治理（消费写/状态流转类，涉库存）★积分商城核心★
  conclusion: STK 库存治理（消费写/状态流转类，涉库存）★积分商城核心★
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · STK 库存治理…

## 定义
STK 库存治理（消费写/状态流转类，涉库存）★积分商城核心★

## 结构
#### STK 库存治理（消费写/状态流转类，涉库存）★积分商城核心★
- □ 预占 vs 实扣时机明确（提交预占/履约实扣；预占超时释放）
- □ **扣减前下限校验前置（库存≥兑换量，硬性项：缺此项=❌，超卖/为负风险）**
- □ 归还触发源齐全（取消/退单/超时/活动结束）+ 归还量正确（活动结束归还剩余非清零）
- □ 缓存与主库一致性（同步时机/以谁为准/同步失败/对账）——若有缓存层
- □ 超卖防护（并发扣减原子性）+ 为负兜底
达标：4/5=✅ | 3/5=⚠️ | 缺扣减校验前置=❌（超卖/为负）| 活动结束清零=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#STK 库存治理（消费写/状态流转类，涉库存）★积分商城核心★` |
