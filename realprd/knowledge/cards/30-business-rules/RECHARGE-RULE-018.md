---
schema_version: 1
id: RECHARGE-RULE-018
type: business-rule
title: recharge · 业务规则
domain: recharge
tags:
- 业务规则
- recharge
- recharge:业务规则
summary: 业务规则 1. 充值操作严格遵循生命周期状态机，不可跳步 2. 每种卡类型 × 每种充值方式 = 一个独立的活动类型，当前有 40+ 种 3. 每种活动类型定义了支持的操作集合（预占/下单/获取URL/通知等），不支持的操作会被拒绝
  4. 幂等保障：重复请求不能导致重复扣款 5. 预占机制：充值前先预占激励库存，失败…
confidence: tentative
source_refs:
- knowledge/product-facts/recharge.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:业务规则
  legacy_type: section
  legacy_path: product-facts/recharge.md
  legacy_line: 11
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务规则
  conclusion: 业务规则 1. 充值操作严格遵循生命周期状态机，不可跳步 2. 每种卡类型 × 每种充值方式 = 一个独立的活动类型，当前有 40+ 种 3. 每种活动类型定义了支持的操作集合（预占/下单/获取URL/通知等），不支持的操作会被拒绝
    4. 幂等保障：重复请求不能导致重复扣款 5. 预占机制：充值前先预占激励库存，失败…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 业务规则

## 定义
业务规则 1. 充值操作严格遵循生命周期状态机，不可跳步 2. 每种卡类型 × 每种充值方式 = 一个独立的活动类型，当前有 40+ 种 3. 每种活动类型定义了支持的操作集合（预占/下单/获取URL/通知等），不支持的操作会被拒绝 4. 幂等保障：重复请求不能导致重复扣款 5. 预占机制：充值前先预占激励库存，失败…

## 结构
#### 业务规则

1. 充值操作严格遵循生命周期状态机，不可跳步
2. 每种卡类型 × 每种充值方式 = 一个独立的活动类型，当前有 40+ 种
3. 每种活动类型定义了支持的操作集合（预占/下单/获取URL/通知等），不支持的操作会被拒绝
4. 幂等保障：重复请求不能导致重复扣款
5. 预占机制：充值前先预占激励库存，失败则取消预占
6. 信用充值：外卖品牌卡支持信用充模式（先用后付）
7. 周期充值：外卖卡支持周期性自动充值
8. **状态机失败分支**：预占失败直接进入终态（不再重试），下单失败进入"待回滚"状态触发回滚补偿流程（取消预占、解冻、红包冲正等） [来源:core层代码分析]
9. **超重试次数保护**：异步任务对同一订单的重试有次数上限，超过重试次数后直接标记为终态，不会无限重试。防止异常订单长期占用系统资源 [来源:core层代码分析]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recharge.md#业务规则` |
