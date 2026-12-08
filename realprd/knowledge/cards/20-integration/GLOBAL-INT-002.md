---
schema_version: 1
id: GLOBAL-INT-002
type: integration
title: global · 外部系统依赖（18个）
domain: global
tags:
- 外部系统依赖
- 18个
- global
- global:外部系统依赖（18个）
summary: 外部系统依赖（18个） 接口级详情见 knowledge/core/global.md。以下为产品视角的分类摘要。 资产核心系统 系统 职责 卡中台交互方式 ------ ------ -------------- 礼品卡系统
  E卡/京品卡的余额管理、下单、可用卡查询、促销活动token校验 JSF 红包系统 红包/…
confidence: tentative
source_refs:
- knowledge/modules/global.md#外部系统依赖（18个）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: global:外部系统依赖（18个）
  legacy_type: section
  legacy_path: modules/global.md
  legacy_line: 115
  legacy_end_line: 149
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# global · 外部系统依赖（18个）

## 定义
外部系统依赖（18个） 接口级详情见 knowledge/core/global.md。以下为产品视角的分类摘要。 资产核心系统 系统 职责 卡中台交互方式 ------ ------ -------------- 礼品卡系统 E卡/京品卡的余额管理、下单、可用卡查询、促销活动token校验 JSF 红包系统 红包/…

## 结构
#### 外部系统依赖（18个）

> 接口级详情见 knowledge/core/global.md。以下为产品视角的分类摘要。

##### 资产核心系统
| 系统 | 职责 | 卡中台交互方式 |
|------|------|--------------|
| 礼品卡系统 | E卡/京品卡的余额管理、下单、可用卡查询、促销活动token校验 | JSF |
| 红包系统 | 红包/赠金的查询、试算、核销（购物卡赠金底层） | JSF |
| 膨胀金/钱包 | 膨胀金资产查询、转E卡 | JSF |
| 消费卡平台CCP | 品牌卡（沃尔玛卡）交易和查询 | JSF |
| 资产账户系统 | 月卡等资产的账户管理和交易 | JSF |
| 饭卡/月卡系统 | 品牌饭卡和月卡规则查询 | JSF |

##### 交易/流程系统
| 系统 | 职责 | 卡中台交互方式 |
|------|------|--------------|
| 激励中台 | 充值活动管理、活动库存预占、**购物卡**档位查询 | JSF + MQ |
| 礼品卡购卡/充值 | 实际执行充值下单、实名认证、风控 | JSF |
| 礼品卡促销 | 膨胀金和礼品卡映射查询 | JSF |
| 台账系统 | 充值订单最终状态确认 | JSF(异步) |
| XBP审批 | 自助认款审批流程 | JSF |
| 备查系统 | 资金核对和认领单管理 | JSF + MQ |

##### 用户/辅助系统
| 系统 | 职责 | 卡中台交互方式 |
|------|------|--------------|
| 营销标签系统 | 新人标查询 | JSF |
| 用户服务 | 实名认证、用户信息 | JSF |
| CRM会员 | 会员卡开通/等级查询 | JSF |
| AI算法平台 | 推荐充值金额预测 | JSF |
| 智能问答AutoBots | AI问答请求/结果轮询/工作流 | JSF |
| 白条红包系统 | 白条红包余额/列表/详情查询 | JSF |

[来源:研发文档 08-外部系统依赖.md]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/modules/global.md#外部系统依赖（18个）` |
