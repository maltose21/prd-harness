---
schema_version: 1
id: SHOPPINGBEANS-RULE-040
type: business-rule
title: 订单后场景自营/POP判断灰度：购物车SKU扩展标签解析，兜底老号段
domain: shoppingbeans
tags:
- 订单后场景自营/POP判断灰度：购物车SKU扩展标签解析
- 兜底老号段
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
summary: 订单后场景（订单完成计算、退款扣豆、手动领取）的自营/POP判断与订单前同受DUCC灰度开关控制：开启时从购物车服务的SKU扩展标签解析经营模式信息判断自营/POP，取不到兜底老号段判断；新旧判定不一致打含订单号的错误日志。订单后场景依赖调用购物车接口获取SKU扩展标签，属跨服务通道依赖
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#代码同步2026-11-admin.shoppingbeans.jd.local
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R035
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 55
  legacy_end_line: 55
  last_verified_basis: legacy_last_verified
  code_anchor: SkuDataTypeCheckDomainServiceImpl.checkAfterOrder
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: 代码同步2026-11-admin.shoppingbeans.jd.local
  conclusion: 订单后场景（订单完成计算、退款扣豆、手动领取）的自营/POP判断与订单前同受DUCC灰度开关控制：开启时从购物车服务的SKU扩展标签解析经营模式信息判断自营/POP，取不到兜底老号段判断；新旧判定不一致打含订单号的错误日志。订单后场景依赖调用购物车接口获取SKU扩展标签，属跨服务通道依赖
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 订单后场景自营/POP判断灰度：购物车SKU扩展标签解析，兜底老号段

## 定义
订单后场景（订单完成计算、退款扣豆、手动领取）的自营/POP判断与订单前同受DUCC灰度开关控制：开启时从购物车服务的SKU扩展标签解析经营模式信息判断自营/POP，取不到兜底老号段判断；新旧判定不一致打含订单号的错误日志。订单后场景依赖调用购物车接口获取SKU扩展标签，属跨服务通道依赖

## 结构
- [admin.shoppingbeans.jd.local-R035] `SkuDataTypeCheckDomainServiceImpl.checkAfterOrder`：订单后场景（订单完成计算、退款扣豆、手动领取）的自营/POP判断与订单前同受DUCC灰度开关控制：开启时从购物车服务的SKU扩展标签解析经营模式信息判断自营/POP，取不到兜底老号段判断；新旧判定不一致打含订单号的错误日志。订单后场景依赖调用购物车接口获取SKU扩展标签，属跨服务通道依赖(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#代码同步2026-11-admin.shoppingbeans.jd.local` |
