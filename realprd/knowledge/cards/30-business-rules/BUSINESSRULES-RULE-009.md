---
schema_version: 1
id: BUSINESSRULES-RULE-009
type: business-rule
title: business-rules · 转赠域规则
domain: business-rules
tags:
- 转赠域规则
- business-rules
- business-rules:转赠域规则
summary: 转赠域规则 规则 适用范围 来源 --- ------ --------- ------ Z1 转赠有次数限制（通过交易账户服务查询） 转赠发起 代码架构 Z2 超时未领取自动退回：充值回发起人账户+红包转移回 转赠过期 代码架构
  Z3 当前支持转赠的卡类型：外卖卡、外卖品牌卡、时尚卡 [待验证:2026-06 可能…
confidence: tentative
source_refs:
- knowledge/domain/business-rules.md#转赠域规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: business-rules:转赠域规则
  legacy_type: section
  legacy_path: domain/business-rules.md
  legacy_line: 111
  legacy_end_line: 122
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 转赠域规则
  conclusion: 转赠域规则 规则 适用范围 来源 --- ------ --------- ------ Z1 转赠有次数限制（通过交易账户服务查询） 转赠发起 代码架构 Z2 超时未领取自动退回：充值回发起人账户+红包转移回 转赠过期
    代码架构 Z3 当前支持转赠的卡类型：外卖卡、外卖品牌卡、时尚卡 [待验证:2026-06 可能…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-rules · 转赠域规则

## 定义
转赠域规则 规则 适用范围 来源 --- ------ --------- ------ Z1 转赠有次数限制（通过交易账户服务查询） 转赠发起 代码架构 Z2 超时未领取自动退回：充值回发起人账户+红包转移回 转赠过期 代码架构 Z3 当前支持转赠的卡类型：外卖卡、外卖品牌卡、时尚卡 [待验证:2026-06 可能…

## 结构
#### 转赠域规则

| # | 规则 | 适用范围 | 来源 |
|---|------|---------|------|
| Z1 | 转赠有次数限制（通过交易账户服务查询） | 转赠发起 | 代码架构 |
| Z2 | 超时未领取自动退回：充值回发起人账户+红包转移回 | 转赠过期 | 代码架构 |
| Z3 | 当前支持转赠的卡类型：外卖卡、外卖品牌卡、时尚卡 [待验证:2026-06 可能已扩展] | 转赠发起 | 代码架构 |
| Z4 | 转赠履约通过MQ事件驱动（收礼/退回/到账回调），非同步调用 | 转赠流程 | core/transfer-gift.md |
| Z5 | 下单失败需双路回滚：红包冲正 + 本金回滚 | 转赠异常 | core/transfer-gift.md |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/business-rules.md#转赠域规则` |
