---
schema_version: 1
id: EXCHANGE-RULE-059
type: business-rule
title: 积分/京豆扣减是调「外部黑盒积分系统」
domain: exchange
tags:
- 兑换
- 是
- 分层模型
- 调用方
- 兑换链路
- 京豆对外门面
- exchange
- exchange-common-risks-002
summary: 是分层模型：调用方（兑换链路）→ 京豆对外门面 → 京豆余额账本（按用户分表 + 乐观锁扣减）最终落账。旧「外部积分系统 / 积分中台黑盒」说法作废
confidence: tentative
source_refs:
- applications/exchange/knowledge/common-risks.md#认知陷阱（旧认知已被代码验证纠正）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-common-risks-002
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/common-risks.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_index_generated_at
  arch: jifen-soa
  rule_type: rule
  trigger: 认知陷阱（旧认知已被代码验证纠正）
  conclusion: 是分层模型：调用方（兑换链路）→ 京豆对外门面 → 京豆余额账本（按用户分表 + 乐观锁扣减）最终落账。旧「外部积分系统 / 积分中台黑盒」说法作废
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分/京豆扣减是调「外部黑盒积分系统」

## 定义
是分层模型：调用方（兑换链路）→ 京豆对外门面 → 京豆余额账本（按用户分表 + 乐观锁扣减）最终落账。旧「外部积分系统 / 积分中台黑盒」说法作废

## 结构
| 积分/京豆扣减是调「外部黑盒积分系统」 | 是**分层模型**：调用方（兑换链路）→ 京豆对外门面 → 京豆余额账本（按用户分表 + 乐观锁扣减）最终落账。旧「外部积分系统 / 积分中台黑盒」说法作废 | 扣分/回滚不是不可见外部调用，落点账本可代码验证；新架构所说「直连」的准确含义是**不经老架构、不经发放SaaS中台**，并非绕过门面直达账本 | `[arch:jifen-soa]` 门面 + `[arch:jingbean-core]` 账本 [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/common-risks.md#认知陷阱（旧认知已被代码验证纠正）` |
