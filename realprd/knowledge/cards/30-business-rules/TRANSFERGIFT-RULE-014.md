---
schema_version: 1
id: TRANSFERGIFT-RULE-014
type: business-rule
title: transfer-gift · 业务规则
domain: transfer-gift
tags:
- 业务规则
- transfer-gift
- transfer-gift:业务规则
summary: 业务规则 1. 转赠流程：核销红包 → 下单 → 等待收礼 2. 收礼流程（履约）：申请充值 → 红包转移 → 完成通知 3. 过期退回：超时未领取 → 申请充值回原账户 → 红包转移回 → 完成通知 4. 转赠次数有限制（通过交易账户服务查询）
  5. 当前支持转赠的卡类型：外卖卡、外卖品牌卡、时尚卡（转时尚卡）
confidence: tentative
source_refs:
- knowledge/product-facts/transfer-gift.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:业务规则
  legacy_type: section
  legacy_path: product-facts/transfer-gift.md
  legacy_line: 11
  legacy_end_line: 18
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务规则
  conclusion: 业务规则 1. 转赠流程：核销红包 → 下单 → 等待收礼 2. 收礼流程（履约）：申请充值 → 红包转移 → 完成通知 3. 过期退回：超时未领取 → 申请充值回原账户 → 红包转移回 → 完成通知 4. 转赠次数有限制（通过交易账户服务查询）
    5. 当前支持转赠的卡类型：外卖卡、外卖品牌卡、时尚卡（转时尚卡）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 业务规则

## 定义
业务规则 1. 转赠流程：核销红包 → 下单 → 等待收礼 2. 收礼流程（履约）：申请充值 → 红包转移 → 完成通知 3. 过期退回：超时未领取 → 申请充值回原账户 → 红包转移回 → 完成通知 4. 转赠次数有限制（通过交易账户服务查询） 5. 当前支持转赠的卡类型：外卖卡、外卖品牌卡、时尚卡（转时尚卡）

## 结构
#### 业务规则

1. 转赠流程：核销红包 → 下单 → 等待收礼
2. 收礼流程（履约）：申请充值 → 红包转移 → 完成通知
3. 过期退回：超时未领取 → 申请充值回原账户 → 红包转移回 → 完成通知
4. 转赠次数有限制（通过交易账户服务查询）
5. 当前支持转赠的卡类型：外卖卡、外卖品牌卡、时尚卡（转时尚卡）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/transfer-gift.md#业务规则` |
