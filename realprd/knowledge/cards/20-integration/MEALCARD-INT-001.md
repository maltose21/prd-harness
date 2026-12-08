---
schema_version: 1
id: MEALCARD-INT-001
type: integration
title: meal-card · 9. RPC 依赖与上下游系统
domain: meal-card
tags:
- '9.'
- RPC
- 依赖与上下游系统
- meal-card
- meal-card:9. RPC 依赖与上下游系统
summary: 9. RPC 依赖与上下游系统 [core:代码分析 + dev-docs/08-外部系统依赖.md / 03-核心业务流程.md] 上游/下游系统 接口/方法 用途 溯源 -------------- ----------
  ------ ------ 饭卡/月卡系统 MealCardBizJsfService ba…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#9. RPC 依赖与上下游系统
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: meal-card:9. RPC 依赖与上下游系统
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 498
  legacy_end_line: 517
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 9. RPC 依赖与上下游系统

## 定义
9. RPC 依赖与上下游系统 [core:代码分析 + dev-docs/08-外部系统依赖.md / 03-核心业务流程.md] 上游/下游系统 接口/方法 用途 溯源 -------------- ---------- ------ ------ 饭卡/月卡系统 MealCardBizJsfService ba…

## 结构
#### 9. RPC 依赖与上下游系统

[core:代码分析 + dev-docs/08-外部系统依赖.md / 03-核心业务流程.md]

| 上游/下游系统 | 接口/方法 | 用途 | 溯源 |
|--------------|----------|------|------|
| 饭卡/月卡系统 MealCardBizJsfService | batchQueryCreditRechargeFee | 品牌饭卡批量查询信用充值费用 | MealCardServiceRpcImpl.java 行68 |
| 饭卡/月卡系统 MealCardBizJsfService | queryMonthlyCardRules | 查询月卡规则(queryType=1,只查明细) | MealCardServiceRpcImpl.java 行97 |
| 资产账户系统 AssetEntityService | queryAssetEntity | 查询月卡账户/可用次数(入参仅pin) | CommonRechargeInfoServiceImpl.java 行451 |
| 激励中台(礼品卡档位) queryGiftCardRechargeInfoStrategy | doBusiness | 查询普通/信用充档位 | MonthlyCardRechargeInfoCheckStrategy.java 行592 |
| 月卡档位 queryMonthlyCardRechargeInfoStrategy | doBusiness | 查询月卡券包档位 | MonthlyCardRechargeInfoCheckStrategy.java 行594 |
| 礼品卡 | queryCardsForSku | 按SKU查可用卡(多张取第一) | 各 Monthly 策略 Step 3 |
| 礼品卡 giftCardQueryServiceRpc | validateGiftCard | 月卡代充本金校验 | CommonRechargeInfoServiceImpl.java 行573 |
| 红包系统 hongBaoSendServiceRpc | validateHbRule | 红包验资 | CommonRechargeInfoServiceImpl.java 行556 |
| 红包系统 | getHongBaoBatchSelectResult | 批量试算 sku 可用/不可用红包 | QueryAndRecommend/StrictSelect 策略 |

调用特征：月卡账户查询、查卡、查档位（礼品卡+月卡+E卡三路）、批量试算红包等均通过 `subJsfTaskExecutor` **并发**执行，单路获取超时 `THREAD_TIMEOUT=1000ms`（CommonRechargeInfoServiceImpl 通用并发常量）；**唯独**提单校验策略 MonthlyCardRechargeInfoCheckStrategy 并行查两档位策略时用其类内私有 `THREAD_TIMEOUT=100ms`（见 §3.4）——两者是不同类的同名常量，不可混用。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#9. RPC 依赖与上下游系统` |
