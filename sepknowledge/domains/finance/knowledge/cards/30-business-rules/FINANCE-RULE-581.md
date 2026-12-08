---
schema_version: 1
id: FINANCE-RULE-581
type: business-rule
title: system-overview · 商品类型体系
domain: finance
tags:
- system-overview
- 商品类型体系
- finance
- finance:system-overview.md#商品类型体系
summary: 商品类型体系
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#商品类型体系
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#商品类型体系
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 111
  legacy_end_line: 131
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 商品类型体系
  conclusion: 商品类型体系
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 商品类型体系

## 定义
商品类型体系

## 结构
#### 商品类型体系

> 27 种活跃类型，决定发放方式、取消规则、支付规则。代码值 4（原 VOP 赠品）、5（原 VOP 卡）已注释移除、9 为编号空缺（**非"废弃"**）。[from:代码 fin-point-mall ExchangeWareTypeEnum]
> ⚠️ 新架构 fin-point-mall 当前**仅 9 类**商品接入了权益发放处理（京东商品、优惠券、京东寄件、京东健康问诊、读书、健康体检、京东支付券、PLUS 异业合作、PLUS 券包包），其余类型暂未接入（请求时提示"未找到权益适配器"）——可能即 fin-pm 当前真实兑换范围。[from:代码 fin-point-mall]

| 类型 | 代码 | 可取消 | 需支付 | 说明 |
|------|------|--------|--------|------|
| 京东商品（SKU）| 1 | ✅ 是 | 是 | 实物商品，走 ERP 物流 |
| 优惠券（COUPON）| 2 | ❌ 否 | 否 | 系统直接发放 |
| 京东自营实物（VOP）| 3 | ❌ 否 | 是 | VOP 下单 |
| 自定义商品（CUSTOM）| 6 | ✅ 是 | 是 | 商家自定义，含 18 种子类型 |
| 权益中心（RIGHTS_PRODUCT）| 7 | ❌ 否 | 是 | 选品市场 SaaS |
| 权益虚拟品卡 | 8 | ❌ 否 | 是 | 虚拟卡密 |
| 商羚实物（SELLING_SKU）| 10 | ✅ 是 | 是 | 商羚平台 |
| 京豆（JING_BEAN）| 18 | ❌ 否 | 是 | 京豆发放 |
| 伊藤商品（GIFT）| 17 | ✅ 是 | 是 | 对接伊藤 |
| 京东寄件（EXPRESS）| 24 | 仅成功后 | 是 | 兑换成功后才可取消 |
| 京东健康（ASK_DOCTOR）| 25 | 仅成功后 | 是 | 同上 |
| 红包 | 23 | ❌ 否 | — | 系统发放（超市卡红包）|
| 科技券 / PLUS 异业 / PLUS 券包 | 28/29/30 | 仅成功后 | 是 | 三类均已接入新架构权益发放，兑换成功后才可取消 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#商品类型体系` |
