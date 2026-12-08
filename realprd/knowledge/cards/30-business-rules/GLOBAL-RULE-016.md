---
schema_version: 1
id: GLOBAL-RULE-016
type: business-rule
title: global · 模块详情加载说明
domain: global
tags:
- 模块详情加载说明
- global
- global:模块详情加载说明
summary: 模块详情加载说明 以下模块详情按需加载。执行 PRD 任务时，根据涉及的模块读取对应文件。 本表是卡平台模块清单（模块检测/归属推断用途）的单一真相源 （域名 / 英文 slug / 文件路径 / 检测关键词）。做模块检测或归属推断的消费方（harvest
  命令与 skill、knowledge-loader、cha…
confidence: tentative
source_refs:
- knowledge/modules/global.md#模块详情加载说明
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:模块详情加载说明
  legacy_type: section
  legacy_path: modules/global.md
  legacy_line: 94
  legacy_end_line: 114
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 模块详情加载说明
  conclusion: 模块详情加载说明 以下模块详情按需加载。执行 PRD 任务时，根据涉及的模块读取对应文件。 本表是卡平台模块清单（模块检测/归属推断用途）的单一真相源 （域名 / 英文 slug / 文件路径 / 检测关键词）。做模块检测或归属推断的消费方（harvest
    命令与 skill、knowledge-loader、cha…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 模块详情加载说明

## 定义
模块详情加载说明 以下模块详情按需加载。执行 PRD 任务时，根据涉及的模块读取对应文件。 本表是卡平台模块清单（模块检测/归属推断用途）的单一真相源 （域名 / 英文 slug / 文件路径 / 检测关键词）。做模块检测或归属推断的消费方（harvest 命令与 skill、knowledge-loader、cha…

## 结构
#### 模块详情加载说明

以下模块详情按需加载。执行 PRD 任务时，根据涉及的模块读取对应文件。

> **本表是卡平台模块清单（模块检测/归属推断用途）的单一真相源**（域名 / 英文 slug / 文件路径 / 检测关键词）。做模块检测或归属推断的消费方（harvest 命令与 skill、knowledge-loader、chat-intake、_meta/graph.md）引用此表，不另维护独立的模块检测清单，避免漂移。（注：`knowledge/index.md` 的文件清单是另一用途——全库文件的填充状态台账，按文件维度跟踪 ✅已填充，不属模块检测清单，不在此约束内。）

| 模块（域名） | 英文 slug | 文件路径（Product 层） | 检测关键词 |
|------|------|---------|---------|
| 结算域 | settlement | knowledge/product-facts/settlement.md | 结算、勾选、使用卡、回滚、混合结算 |
| "我的"域 | my-cards | knowledge/product-facts/my-cards.md | 我的卡、卡列表、卡详情、余额汇总、膨胀金 |
| 充值域 | recharge | knowledge/product-facts/recharge.md | 充值、预占、下单、支付、送礼 |
| 推荐域 | recommendation | knowledge/product-facts/recommendation.md | 推荐、即买即用、充值档位、商详、购物车 |
| 转赠域 | transfer-gift | knowledge/product-facts/transfer-gift.md | 转赠、送礼、收礼、退回 |
| 认款域 | claim-fund | knowledge/product-facts/claim-fund.md | 认款、审批、XBP、台账 |
| 店铺展示域 | shop-display | knowledge/product-facts/shop-display.md | 店铺、直播、会员中心、品牌卡余额、入会、选优 |
| 饭卡域 | meal-card | knowledge/product-facts/meal-card.md | 饭卡、品牌饭卡、代我充、超级月卡、月卡、直充、JD饭卡 |

**加载方式**：PM 在对话开头声明"本次涉及XX模块"，AI 自行读取对应文件。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/modules/global.md#模块详情加载说明` |
