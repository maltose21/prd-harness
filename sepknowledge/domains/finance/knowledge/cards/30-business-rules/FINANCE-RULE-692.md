---
schema_version: 1
id: FINANCE-RULE-692
type: business-rule
title: thinking-model-grading · REV 逆向辨别…
domain: finance
tags:
- thinking-model-grading
- REV 逆向辨别（任意含"退/取消/回滚
- finance
- finance:thinking-model-grading.md#REV 逆向辨别（任意含"退/取消/回滚"）★积分商城防越界★
summary: REV 逆向辨别（任意含"退/取消/回滚"）★积分商城防越界★
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#REV 逆向辨别（任意含"退/取消/回滚"）★积分商城防越界★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#REV 逆向辨别（任意含"退/取消/回滚"）★积分商城防越界★
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 178
  legacy_end_line: 185
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: REV 逆向辨别（任意含"退/取消/回滚"）★积分商城防越界★
  conclusion: REV 逆向辨别（任意含"退/取消/回滚"）★积分商城防越界★
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · REV 逆向辨别…

## 定义
REV 逆向辨别（任意含"退/取消/回滚"）★积分商城防越界★

## 结构
#### REV 逆向辨别（任意含"退/取消/回滚"）★积分商城防越界★
- □ **CN5 对号入座：本次"退/取消"是 退积分/退券/取消(本域) 还是 退款/物流(越界)？（硬性项：误纳入退款/物流=❌越界）**
- □ 退积分与返限购资格是否解耦（效期断开 CN7）
- □ 可退窗口判定（券未过期/权益未用/未发货 CN8）
- □ 多入口逆向一致性收口（防旁路套利 CN9）
- □ 过期退触发源消歧（过期mq/退款mq/主动 CN6）——若异步触发
达标：4/5=✅ | 3/5=⚠️ | CN5误判越界=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#REV 逆向辨别（任意含"退/取消/回滚"）★积分商城防越界★` |
