---
schema_version: 1
id: FINANCE-RULE-573
type: business-rule
title: system-overview · 核心概念
domain: finance
tags:
- system-overview
- 核心概念
- finance
- finance:system-overview.md#核心概念
summary: 核心概念
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#核心概念
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#核心概念
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 13
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 核心概念
  conclusion: 核心概念
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 核心概念

## 定义
核心概念

## 结构
#### 核心概念

| 术语 | 含义 | 易混淆点 |
|------|------|----------|
| 兑换单 | 用户发起一次兑换产生的订单，积分商城核心实体 | 不等于 ERP 订单——兑换单是积分商城内部单，ERP 订单是物流侧单；一个兑换单可能不产生 ERP 订单（虚拟商品）[from:代码] |
| 活动 | 承载商品的容器，有时间范围和状态 | 活动≠促销——活动是商品上架的必要容器，不一定有优惠 [from:代码] |
| 活动商品 | 绑定到活动的可兑换商品，有独立库存 | 与商品不同——活动商品=商品+活动+库存+价格，同一商品可绑定到不同活动 [from:代码] |
| 商品类型 | 27 种活跃类型，决定发放方式、是否可取消、支付方式 | 类型名有历史命名混淆：如"京东自营实物（VOP）"实际走 VOP 下单而非京东自营物流；"自定义商品"含 18 种子类型；代码值 4、5 已注释移除、9 为编号空缺（非"废弃"）[from:代码] |
| 商铺 | 商家在平台上的店铺 | 商户=Business、店铺=Shop，一个商户可有多个店铺 [from:代码] |
| 积分渠道 | 对接积分来源/发放的渠道配置，**双层并存** | 不是单一概念：jd-sep 侧是**渠道适配选择层**（决定调哪个后端扣分 + 返利风控 + 运营后台配置）[arch:jd-sep]；sep-score 侧是 **SaaS 积分发放规则层**（发放计划/规则）[arch:point-shop-sep-score]。两者层次不同，**非迁移关系** [from:代码] |
| 京豆余额（C 端用户） | 用户个人可用的京豆/积分余额，权威账本在 jingbean-core、经对外门面 jifen-soa 读写 | 不是积分商城自存——积分商城只是调用方；与下方"业务方发豆预算池"是**两个层次**，不要混为一谈 [arch:jingbean-core] [arch:jifen-soa] [from:代码] |
| 业务方发豆预算池 | 业务方用于发放京豆的预算额度池，由京豆生态 jpos.work 维护 | **只减不加**（无充值入口）、异步对账、**最终一致非强一致**；与 C 端用户京豆余额不是同一层，PRD 写"余额"时先判属哪层 [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#核心概念` |
