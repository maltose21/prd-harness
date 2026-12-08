---
schema_version: 1
id: AGGREGATE-INT-001
type: integration
title: call-chains · 2. 外部系统依赖总表（18 个 /…
domain: aggregate
tags:
- '2.'
- 外部系统依赖总表
- '18'
- 个
- 代码严格
- '40'
- 接口
- '23'
summary: 2. 外部系统依赖总表（18 个 / 代码严格 40 接口·23 命名空间） 依赖计数双口径（并存，防低估链路） [core:global.md §外部系统依赖]： - 业务域口径 = 18 个 （本表主视图，便于阅读）：dev-docs/08
  总览写"17个"，正文列 18 个实体（B2B 用户单列 + 白条红包）…
confidence: tentative
source_refs:
- knowledge/core/_aggregate/call-chains.md#2. 外部系统依赖总表（18 个 / 代码严格 40 接口·23 命名空间）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: call-chains:2. 外部系统依赖总表（18 个 / 代码严格 40 接口·23 命名空间）
  legacy_type: section
  legacy_path: core/_aggregate/call-chains.md
  legacy_line: 50
  legacy_end_line: 84
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# call-chains · 2. 外部系统依赖总表（18 个 /…

## 定义
2. 外部系统依赖总表（18 个 / 代码严格 40 接口·23 命名空间） 依赖计数双口径（并存，防低估链路） [core:global.md §外部系统依赖]： - 业务域口径 = 18 个 （本表主视图，便于阅读）：dev-docs/08 总览写"17个"，正文列 18 个实体（B2B 用户单列 + 白条红包）…

## 结构
#### 2. 外部系统依赖总表（18 个 / 代码严格 40 接口·23 命名空间）

> **依赖计数双口径（并存，防低估链路）** [core:global.md §外部系统依赖]：
> - **业务域口径 = 18 个**（本表主视图，便于阅读）：dev-docs/08 总览写"17个"，正文列 18 个实体（B2B 用户单列 + 白条红包），global.md 已统一按 18 对齐。18 是把同家族多命名空间合表所得。
> - **代码严格口径 = 40 个 Consumer 接口 / 23 个独立外部 SDK 根命名空间**：`spring-config-jsf.xml`（唯一 JSF Consumer 声明处）去重后得，RpcImpl 防腐类 20 个（一个 RpcImpl 常封装同系统 2-3 接口）。同家族在代码里是多命名空间（如 giftcard 家族 3 个 `com.jd.giftcardsoa`/`.soa.promotion`/`.soa.purchase`；红包家族 4 个 `myhongbao`/`hongbao.trade`/`hongbaocube`/`jdt.jdtx.vip.prize`；finance 2 个 asset.account/asset.bill）。
> 用途：业务分组便于阅读，代码计数防"只依赖 18 个下游"的链路遗漏。

| # | 外部系统 | 依赖模块 | 方式 | 用途 | 备注 |
|---|---------|---------|------|------|------|
| 1 | 礼品卡系统（GiftCard SOA） | shop-display, my-cards, recharge, recommendation, transfer-gift, settlement | JSF双机房 | 本金增删改查、查卡、提单、绑码、退款转移 | 接口最多 |
| 2 | 红包系统 | shop-display, my-cards, recharge, recommendation, transfer-gift, settlement | JSF | 赠金查询/试算/核销/冲正/转移/规则校验/按订单回滚 | 核销200/冲正301；灰度回滚交易侧 success=true 或固定码318成功、发放侧仅 success=true，318不是可执行 DUCC 白名单 |
| 3 | 膨胀金/钱包 | shop-display, my-cards, transfer-gift | JSF | 膨胀金列表/统计/冻结解冻/转E卡 | — |
| 4 | 消费卡平台 CCP | settlement | JSF+MQ | 沃尔玛卡使用/回滚/查询 | 已降级 |
| 5 | 资产账户系统 | shop-display（余额组成）, settlement（月卡）, meal-card（月卡账户）, recommendation | JSF | 月卡账户管理、充值消费/回滚、余额成分 | — |
| 6 | 饭卡/月卡系统（MealCard SOA） | meal-card | JSF | 信用充费用查询、月卡规则查询 | 仅2个方法 |
| 7 | 激励中台 | recharge, recommendation, transfer-gift | JSF+MQ | 充值档位查询、库存预占 | MQ:预占取消/更新 |
| 8 | 礼品卡购卡/充值 | recharge, transfer-gift | JSF | 充值下单/反查/支付链接/回滚、实名、**风控** | vendor 风控 promotionRisk 走此系统 |
| 9 | 礼品卡促销 | recommendation, transfer-gift | JSF | 膨胀金↔礼品卡映射、E卡促销token、营销活动 | — |
| 10 | 台账系统 | recharge（异步） | JSF | 充值订单终态确认 | — |
| 11 | XBP 审批系统 | claim-fund | JSF | 创建/查询审批工单 | — |
| 12 | 备查系统 | claim-fund | JSF+MQ | 查备查资金、创建（当前 MQ 驱动） | — |
| 13 | 用户服务 | claim-fund, recommendation | JSF | 实名认证、B/C 端 pin 判断、B端用户 | 含 B2B 合并 |
| 14 | 营销标签系统 | recommendation | JSF | 批量校验新人标 | 卡中台自行调用（非结算传入） |
| 15 | CRM 会员系统 | global（会员开卡） | JSF | 会员卡开通/查询、等级 | — |
| 16 | AI 算法推理平台 | recommendation | JSF | 算法档位预测 | — |
| 17 | 智能问答 AutoBots | claim-fund（AI 预审） | JSF | AI 工作流（认款预审） | — |
| 18 | 白条红包系统 | global（查询） | JSF | 白条红包余额/列表/详情 | — |

> ⚠️ **graph.md 依赖漏记（本次发现，Task 3 已同步修正 graph.md）**：
> 1. 转赠域实际依赖礼品卡购卡+红包+膨胀金+激励中台，graph.md 只列了"交易账户服务"（而交易账户实际在 shop-display 查余额组成用）
> 2. 认款域实际还依赖备查系统、用户服务、AutoBots，graph.md 只列 XBP
> 3. 充值域实际还依赖激励中台、膨胀金、礼品卡购卡，graph.md 只列礼品卡+红包

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/_aggregate/call-chains.md#2. 外部系统依赖总表（18 个 / 代码严格 40 接口·23 命名空间）` |
