---
schema_version: 1
id: FINANCE-RULE-030
type: business-rule
title: 库存占用与积分扣减的顺序与一致性
domain: finance
tags:
- 跨模块
- 库存占用与积分扣减的顺序与一致性
- XM
- '3'
- 兑换需同时操作库存
- 占用
- 和积分
- 扣减
summary: XM-3 库存占用与积分扣减的顺序与一致性 兑换需同时操作库存（占用）和积分（扣减），两个写操作的顺序与失败补偿。 - 设计参考：先占库存（防超卖）后扣积分（可冲正回滚） - 积分扣减最终落点取决于渠道：京豆计价的兑换经 京豆对外门面
  落到 京豆余额账本 ，非京豆租户落各自会员积分系统（见 XM-4、XM-7）；扣减…
confidence: tentative
source_refs:
- domains/finance/knowledge/cross-module-rules.md#cross-module-rules
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-XM-3
  legacy_type: cross_module
  legacy_path: domains/finance/knowledge/cross-module-rules.md
  legacy_line: 63
  legacy_end_line: 68
  last_verified_basis: legacy_index_generated_at
  rule_type: cross_module
  trigger: cross-module-rules
  conclusion: XM-3 库存占用与积分扣减的顺序与一致性 兑换需同时操作库存（占用）和积分（扣减），两个写操作的顺序与失败补偿。 - 设计参考：先占库存（防超卖）后扣积分（可冲正回滚） - 积分扣减最终落点取决于渠道：京豆计价的兑换经
    京豆对外门面 落到 京豆余额账本 ，非京豆租户落各自会员积分系统（见 XM-4、XM-7）；扣减…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 库存占用与积分扣减的顺序与一致性

## 定义
XM-3 库存占用与积分扣减的顺序与一致性 兑换需同时操作库存（占用）和积分（扣减），两个写操作的顺序与失败补偿。 - 设计参考：先占库存（防超卖）后扣积分（可冲正回滚） - 积分扣减最终落点取决于渠道：京豆计价的兑换经 京豆对外门面 落到 京豆余额账本 ，非京豆租户落各自会员积分系统（见 XM-4、XM-7）；扣减…

## 结构
##### XM-3 库存占用与积分扣减的顺序与一致性
兑换需同时操作库存（占用）和积分（扣减），两个写操作的顺序与失败补偿。
- 设计参考：先占库存（防超卖）后扣积分（可冲正回滚）
- 积分扣减最终落点取决于渠道：京豆计价的兑换经**京豆对外门面**落到**京豆余额账本**，非京豆租户落各自会员积分系统（见 XM-4、XM-7）；扣减失败时需冲正、库存需归还，逆向补偿带幂等键防重（与 CN1 扣减、E3 回滚范围关联）[from:代码]
- ⚠️ [需确认:研发] 积分扣减失败时已占库存如何释放？老链路本地积分流水与京豆账本如何对账？

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/cross-module-rules.md#cross-module-rules` |
