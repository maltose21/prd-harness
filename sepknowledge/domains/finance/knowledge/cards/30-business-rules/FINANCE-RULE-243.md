---
schema_version: 1
id: FINANCE-RULE-243
type: business-rule
title: error-codes · P-7xxx 混合支付 / 京东内单…
domain: finance
tags:
- error-codes
- P-7xxx 混合支付 / 京东内单 /
- finance
- finance:error-codes.md#P-7xxx 混合支付 / 京东内单 / 验证码
summary: P-7xxx 混合支付 / 京东内单 / 验证码
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-7xxx 混合支付 / 京东内单 / 验证码
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#P-7xxx 混合支付 / 京东内单 / 验证码
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 245
  legacy_end_line: 266
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: P-7xxx 混合支付 / 京东内单 / 验证码
  conclusion: P-7xxx 混合支付 / 京东内单 / 验证码
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · P-7xxx 混合支付 / 京东内单…

## 定义
P-7xxx 混合支付 / 京东内单 / 验证码

## 结构
#### P-7xxx 混合支付 / 京东内单 / 验证码

| 错误码 | 内部信息 | 用户提示 |
|--------|---------|---------|
| P-7001 | 查询租户支付信息失败 | 查询租户支付信息失败 |
| P-7002 | 商家未开启现金支付 | 商家未开启现金支付 |
| P-7003 | 京东内单设置促销pin失败 | 京东内单设置促销pin失败 |
| P-7004 | 京东内单未命中预设促销 | 京东内单未命中预设促销 |
| P-7005 | 京东内单下单失败 | 京东内单下单失败 |
| P-7006 | 当前优惠金额超过兑换金额 | 当前优惠金额超过兑换金额 |
| P-7007 | 短信验证码错误或已失效 | 短信验证码错误或已失效 |
| P-7008 | 积理优惠券不存在 | 积理优惠券不存在 |
| P-7009 | 优惠券类型不支持 | 优惠券类型不支持 |
| P-7010 | 京东内单优惠券已经兑换 | 京东内单优惠券已经兑换 |
| P-7011 | 京东内单库存不足 | 京东内单库存不足 |
| P-7012 | 京东ERP订单下单遇到问题，请稍后再试 | 下单遇到问题，请稍后再试 |
| P-7013 | 您选择的收货地址暂时不支持配送，请重新选择 | 同左 |
| P-7014 | 活动商品金额发生变化，暂时无法兑换 | 同左 |
| P-7015 | 您当前未在京东完成车辆绑定，请您绑定车辆后再进行兑换～ | 同左 |
| P-7016 | 很遗憾，本次兑换失败。去看看其他可兑换的服务吧，总有一款适合你！ | 同左 |
| P-7017 | 活动太火爆啦没抢到，请看一下其他权益吧~ | 同左（风控拦截统一码，2026-07 统一替换优惠券/京东内单/支付券/PLUS异业四类风控拦截的旧码；文案委婉化不暴露"被风控"）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-7xxx 混合支付 / 京东内单 / 验证码` |
