---
schema_version: 1
id: RECOMMENDATION-INT-001
type: integration
title: recommendation · 上下游依赖（RPC 接口层）
domain: recommendation
tags:
- 上下游依赖
- RPC
- 接口层
- recommendation
- recommendation:上下游依赖（RPC 接口层）
summary: 上下游依赖（RPC 接口层） 方向 系统/模块 RPC 接口 ------ ---------- --------- 下游（数据源） 礼品卡系统 myGiftCardServiceRpc.queryAllCardsBySkus
  、 queryGiftCardPromotionInfo 、 checkPromotion…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#上下游依赖（RPC 接口层）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: recommendation:上下游依赖（RPC 接口层）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 195
  legacy_end_line: 207
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 上下游依赖（RPC 接口层）

## 定义
上下游依赖（RPC 接口层） 方向 系统/模块 RPC 接口 ------ ---------- --------- 下游（数据源） 礼品卡系统 myGiftCardServiceRpc.queryAllCardsBySkus 、 queryGiftCardPromotionInfo 、 checkPromotion…

## 结构
#### 上下游依赖（RPC 接口层）

| 方向 | 系统/模块 | RPC 接口 |
|------|----------|---------|
| 下游（数据源） | 礼品卡系统 | `myGiftCardServiceRpc.queryAllCardsBySkus`、`queryGiftCardPromotionInfo`、`checkPromotionToken` |
| 下游（数据源） | 红包系统 | `hongBaoSendServiceRpc.validateHbRule` |
| 下游（数据源） | 激励系统 | 购物卡充值档位+预占库存 |
| 下游（数据源） | 营销标签系统 | `NewUserTagsExport.batchValidUser` |
| 下游（数据源） | AI算法服务 | `InferenceService.queryModelPredict` |
| 下游（数据源） | 标签匹配服务（label-match-server） | `IRuleMatchServiceRpc.queryCrowdMatchInfo`（人群池圈人，2026-11 新增防腐层：domain=9、sourceCode=63192、code=200 才成功、pass==1 才算命中、缺失池转 false、仅请求池回填不扩大授权范围）[core:代码分析 2026-11 RuleMatchServiceRpcImpl.java:54-78] |

[core:代码分析 virtual-card-sdk RPC依赖]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#上下游依赖（RPC 接口层）` |
