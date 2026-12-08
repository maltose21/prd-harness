---
schema_version: 1
id: RECOMMENDATION-RULE-001
type: business-rule
title: recommendation · 推档位接口入口
domain: recommendation
tags:
- 推档位接口入口
- recommendation
- recommendation:推档位接口入口
summary: 推档位接口入口 - JSF接口 ： VirtualCardQueryService.recommendRechargeInfo - 内部路由 ： RecommendRechargeInfoService.execute() →
  通过 DUCC 配置的 RecommendRechargeBizSceneStrategy…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#推档位接口入口
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:推档位接口入口
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 6
  legacy_end_line: 20
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 推档位接口入口
  conclusion: 推档位接口入口 - JSF接口 ： VirtualCardQueryService.recommendRechargeInfo - 内部路由 ： RecommendRechargeInfoService.execute()
    → 通过 DUCC 配置的 RecommendRechargeBizSceneStrategy…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 推档位接口入口

## 定义
推档位接口入口 - JSF接口 ： VirtualCardQueryService.recommendRechargeInfo - 内部路由 ： RecommendRechargeInfoService.execute() → 通过 DUCC 配置的 RecommendRechargeBizSceneStrategy…

## 结构
#### 推档位接口入口

- **JSF接口**：`VirtualCardQueryService.recommendRechargeInfo`
- **内部路由**：`RecommendRechargeInfoService.execute()` → 通过 DUCC 配置的 `RecommendRechargeBizSceneStrategyConfig` 按 `bizSceneCode` 路由到具体策略类
- **核心策略类**：
  - `ShoppingCardRechargeInfoStrategy` — 结算即买即用（购物卡+E卡）主策略
  - `ShoppingCardRechargeInfoSimpleStrategy` — 简化版推档位
  - `ShoppingCardRechargeInfoQueryAndRecommendStrategy` — 查询+推荐组合
  - `ShoppingCardRechargeInfoStrictSelectStrategy` — 严选模式
  - `CardRightRechargeInfoStrategy` — 商详卡权益楼层
  - `MonthlyCardRechargeInfo*Strategy` — 月卡相关
  - `CardBalanceActivityRecommendStrategy` — 订单列表卡推荐（2026-11 新增，挂 `GroupRecommendRechargeInfoService`，按 DUCC `recommendStrategyName` 路由）[core:代码分析 2026-11]

[core:代码分析 RecommendRechargeInfoService.java]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#推档位接口入口` |
