---
schema_version: 1
id: TRANSFERGIFT-RULE-015
type: business-rule
title: transfer-gift · 业务流程
domain: transfer-gift
tags:
- 业务流程
- transfer-gift
- transfer-gift:业务流程
summary: 业务流程 发起转赠 ：用户选卡和金额 → 校验并核销红包 → 下单 → 等待对方领取 收礼（履约） ：收礼人点击领取 → 申请充值到收礼人账户 → 红包转移 → 完成通知 过期退回 ：超时未领取 → 申请充值回发起人账户 →
  红包转移回 → 完成通知 异常分支 ： - 核销红包失败 → 流程终止，不下单 - 下单后需…
confidence: tentative
source_refs:
- knowledge/product-facts/transfer-gift.md#业务流程
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:业务流程
  legacy_type: section
  legacy_path: product-facts/transfer-gift.md
  legacy_line: 19
  legacy_end_line: 30
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务流程
  conclusion: 业务流程 发起转赠 ：用户选卡和金额 → 校验并核销红包 → 下单 → 等待对方领取 收礼（履约） ：收礼人点击领取 → 申请充值到收礼人账户 → 红包转移 → 完成通知 过期退回 ：超时未领取 → 申请充值回发起人账户
    → 红包转移回 → 完成通知 异常分支 ： - 核销红包失败 → 流程终止，不下单 - 下单后需…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 业务流程

## 定义
业务流程 发起转赠 ：用户选卡和金额 → 校验并核销红包 → 下单 → 等待对方领取 收礼（履约） ：收礼人点击领取 → 申请充值到收礼人账户 → 红包转移 → 完成通知 过期退回 ：超时未领取 → 申请充值回发起人账户 → 红包转移回 → 完成通知 异常分支 ： - 核销红包失败 → 流程终止，不下单 - 下单后需…

## 结构
#### 业务流程

**发起转赠**：用户选卡和金额 → 校验并核销红包 → 下单 → 等待对方领取

**收礼（履约）**：收礼人点击领取 → 申请充值到收礼人账户 → 红包转移 → 完成通知

**过期退回**：超时未领取 → 申请充值回发起人账户 → 红包转移回 → 完成通知

**异常分支**：
- 核销红包失败 → 流程终止，不下单
- 下单后需取消 → 冲正红包 + 回滚本金

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/transfer-gift.md#业务流程` |
