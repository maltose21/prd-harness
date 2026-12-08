---
schema_version: 1
id: POINTPAY-RULE-021
type: business-rule
title: 把「积分中台」当外部黑盒、不可见、不可验证
domain: point-pay
tags:
- 积分支付
- 京豆余额是
- 分层可验证模型
- 调用方
- 积分商城
- 对外门面
- point-pay
- point-pay-common-risks-001
summary: 京豆余额是分层可验证模型：调用方（积分商城）→ 对外门面（包装统一的发放/扣减/查询/回滚能力）→ 余额账本（按用户分片记账、以余额充足为前提做并发安全扣减、并有交易防重）。账本已可本地查证，「外部黑盒」说法作废
confidence: tentative
source_refs:
- applications/point-pay/knowledge/common-risks.md#认知陷阱（错误模型 → 已验证事实）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-common-risks-001
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/common-risks.md
  legacy_line: 14
  legacy_end_line: 14
  last_verified_basis: legacy_index_generated_at
  arch: multi
  rule_type: rule
  trigger: 认知陷阱（错误模型 → 已验证事实）
  conclusion: 京豆余额是分层可验证模型：调用方（积分商城）→ 对外门面（包装统一的发放/扣减/查询/回滚能力）→ 余额账本（按用户分片记账、以余额充足为前提做并发安全扣减、并有交易防重）。账本已可本地查证，「外部黑盒」说法作废
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 把「积分中台」当外部黑盒、不可见、不可验证

## 定义
京豆余额是分层可验证模型：调用方（积分商城）→ 对外门面（包装统一的发放/扣减/查询/回滚能力）→ 余额账本（按用户分片记账、以余额充足为前提做并发安全扣减、并有交易防重）。账本已可本地查证，「外部黑盒」说法作废

## 结构
| 把「积分中台」当**外部黑盒**、不可见、不可验证 | 京豆余额是**分层可验证模型**：调用方（积分商城）→ 对外门面（包装统一的发放/扣减/查询/回滚能力）→ 余额账本（按用户分片记账、以余额充足为前提做并发安全扣减、并有交易防重）。账本已可本地查证，「外部黑盒」说法作废 | [arch:multi]（账本 [arch:jingbean-core] + 门面 [arch:jifen-soa]） | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/common-risks.md#认知陷阱（错误模型 → 已验证事实）` |
