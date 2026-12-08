---
schema_version: 1
id: FINANCE-RULE-481
type: business-rule
title: error-codes · 长码 取消兑换增量 / 转发新积分商城
domain: finance
tags:
- error-codes
- 长码 取消兑换增量 / 转发新积分商城
- finance
- finance:error-codes.md#长码 取消兑换增量 / 转发新积分商城
summary: 长码 取消兑换增量 / 转发新积分商城
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#长码 取消兑换增量 / 转发新积分商城
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#长码 取消兑换增量 / 转发新积分商城
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 571
  legacy_end_line: 596
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 长码 取消兑换增量 / 转发新积分商城
  conclusion: 长码 取消兑换增量 / 转发新积分商城
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 长码 取消兑换增量 / 转发新积分商城

## 定义
长码 取消兑换增量 / 转发新积分商城

## 结构
##### 长码 取消兑换增量 / 转发新积分商城

| code | 内部信息 | 用户提示 |
|------|---------|---------|
| 1028001 | user_pin 必传 | user_pin 必传 |
| 1029001 | 兑换单id 必传 | 兑换单id 必传 |
| 1030001 | 插入取消兑换操作记录失败 | 插入取消兑换操作记录失败 |
| 1031001 | 取消兑换失败 | 取消兑换失败 |
| 1032001 | 取消兑换中操作数据库失败 | 取消兑换中操作数据库失败 |
| 4024001 | 更新积分状态失败 | 更新积分状态失败 |
| 4025001 | 更新发送权益状态失败 | 更新发送权益状态失败 |
| 8019001 | 记录库存扣减信息失败 | 记录库存扣减信息失败 |
| 8021001 | 补偿库存扣减日志失败 | 补偿库存扣减日志失败 |
| 2000200 | 优惠券权益发放失败（转发新积分商城） | 优惠券权益发放失败 |
| 2000201 | 很抱歉，活动暂不支持兑换！ | 很抱歉，活动暂不支持兑换！ |
| 2000202 | 您已经参加过此活动，下次再来~ | 您已经参加过此活动，下次再来~ |
| 2000203 | 当前兑换排队中，请您稍后再尝试！ | 当前兑换排队中，请您稍后再尝试！ |
| 2000204 | 很抱歉，活动遇到问题无法兑换！ | 很抱歉，活动遇到问题无法兑换！ |
| 2000205 | 积分不足！ | 积分不足！ |
| 2000206 | 您已兑换过，请查看兑换记录！ | 您已兑换过，请查看兑换记录！ |
| 2000207 | 很抱歉，活动遇到问题无法兑换！ | 很抱歉，活动遇到问题无法兑换！ |

> jd-sep 内嵌子枚举 `SepSoaResponseEnum` 是 SOA 层 code 到 `SepFacadeResponseEnum` 的映射表（取消兑换/修改地址/外部地址），不新增 code，此处不重复列出。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#长码 取消兑换增量 / 转发新积分商城` |
