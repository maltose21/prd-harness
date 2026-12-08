---
schema_version: 1
id: FINANCE-RULE-318
type: business-rule
title: error-codes · P-2000xxx C端归类码 / 权…
domain: finance
tags:
- error-codes
- P-2000xxx C端归类码 / 权益
- finance
- finance:error-codes.md#P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件
summary: P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 332
  legacy_end_line: 358
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件
  conclusion: P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · P-2000xxx C端归类码 / 权…

## 定义
P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件

## 结构
#### P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件

> 这一段是面向 C 端用户的归类兜底码，多个底层错误会归并到这里展示给用户。

| 错误码 | 内部信息 | 用户提示 |
|--------|---------|---------|
| P-2000200 | 优惠券权益发放失败 | 优惠券权益发放失败 |
| P-2000201 | 很抱歉，活动暂不支持兑换！ | 很抱歉，活动暂不支持兑换！ |
| P-2000202 | 您已经参加过此活动，下次再来~（已废弃） | 同左 |
| P-2000203 | 当前兑换排队中，请您稍后再尝试！（已废弃） | 同左 |
| P-2000204 | 很抱歉，活动遇到问题无法兑换！（已废弃） | 同左 |
| P-2000205 | 积分不足！ | 积分不足！ |
| P-2000206 | 您已兑换过，请查看兑换记录！ | 您已兑换过，请查看兑换记录！ |
| P-2000207 | 很抱歉，活动遇到问题无法兑换！ | 很抱歉，活动遇到问题无法兑换！ |
| P-2000208 | 很抱歉，白条券权益发放失败！ | 很抱歉，白条券权益发放失败！ |
| P-2000209 | 更新兑换单业务单号失败 | 更新兑换单业务单号失败 |
| P-2000210 | 白条券取消验资失败 | 同左（白条券取消前验资接口失败，2026-08 新增）|
| P-2000211 | 白条券取消验资异常 | 同左（白条券取消前验资接口异常，2026-08 新增）|
| P-2000300 | 很抱歉，没抢到~（PLUS券包） | 很抱歉，没抢到~ |
| P-2000301 | 活动火爆，请稍后再试～（PLUS券包） | 活动火爆，请稍后再试～ |
| P-2000302 | PLUS券包权益发放失败 | PLUS券包权益发放失败 |
| P-2000303 | 寄件权益无法取消 | 寄件权益无法取消 |
| P-2000304 | 寄件权益取消异常 | 寄件权益取消异常 |
| P-2000305 | 到达最大重试次数 | 到达最大重试次数 |
| P-2000306 | 取消兑换回滚类型不支持 | 取消兑换回滚类型不支持 |
| P-2000307 | 该权益不允许仅退积分 | 该权益不允许仅退积分 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-2000xxx C端归类码 / 权益 / PLUS券包 / 寄件` |
