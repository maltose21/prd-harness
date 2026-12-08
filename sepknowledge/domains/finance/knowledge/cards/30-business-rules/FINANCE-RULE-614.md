---
schema_version: 1
id: FINANCE-RULE-614
type: business-rule
title: CN9 多入口逆向一致性收口（防旁路套利）
domain: finance
tags:
- CN9
- 多入口逆向一致性收口
- 防旁路套利
- 同一笔兑换有几个取消
- 退入口
- plus自建页
- 积分商城页
- finance
summary: 同一笔兑换有几个取消/退入口（plus自建页/积分商城页/客服）？某入口禁止时其他入口是否也禁（防黄牛找旁路链接绕过）？按什么维度统一屏蔽（业务组+券类型）？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#消费/核销类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-CN9
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 111
  legacy_end_line: 111
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 消费/核销类因子
  conclusion: 同一笔兑换有几个取消/退入口（plus自建页/积分商城页/客服）？某入口禁止时其他入口是否也禁（防黄牛找旁路链接绕过）？按什么维度统一屏蔽（业务组+券类型）？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# CN9 多入口逆向一致性收口（防旁路套利）

## 定义
同一笔兑换有几个取消/退入口（plus自建页/积分商城页/客服）？某入口禁止时其他入口是否也禁（防黄牛找旁路链接绕过）？按什么维度统一屏蔽（业务组+券类型）？

## 结构
| CN9 | 多入口逆向一致性收口（防旁路套利）| 同一笔兑换有几个取消/退入口（plus自建页/积分商城页/客服）？某入口禁止时其他入口是否也禁（防黄牛找旁路链接绕过）？按什么维度统一屏蔽（业务组+券类型）？ | 旁路入口套利（真实坑：黄牛用积分商城链接退plus过期券）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#消费/核销类因子` |
