---
schema_version: 1
id: RECOMMENDATION-RULE-015
type: business-rule
title: recommendation · 充值活动查询的风控抹赠金（Rec…
domain: recommendation
tags:
- 充值活动查询的风控抹赠金
- RechargeRiskHelper
- 2026-07
- 抽为共用
- 2026-11
- 编排器化
- recommendation
- recommendation:充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用，2026-11 编排器化）
summary: 充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用，2026-11 编排器化） 购物卡充值活动查询完成后，触发一次风控判断，命中风控则 抹掉本次返回的所有卡所有档位的赠品信息 （赠金置 0、清空赠品、打风控标记）。2026-07
  把此逻辑从老的购物卡充值查询策略（QueryGif…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用，2026-11 编排器化）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用，2026-11 编排器化）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 391
  legacy_end_line: 411
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用，2026-11 编排器化）
  conclusion: 充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用，2026-11 编排器化） 购物卡充值活动查询完成后，触发一次风控判断，命中风控则 抹掉本次返回的所有卡所有档位的赠品信息 （赠金置
    0、清空赠品、打风控标记）。2026-07 把此逻辑从老的购物卡充值查询策略（QueryGif…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 充值活动查询的风控抹赠金（Rec…

## 定义
充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用，2026-11 编排器化） 购物卡充值活动查询完成后，触发一次风控判断，命中风控则 抹掉本次返回的所有卡所有档位的赠品信息 （赠金置 0、清空赠品、打风控标记）。2026-07 把此逻辑从老的购物卡充值查询策略（QueryGif…

## 结构
#### 充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用，2026-11 编排器化）

> 购物卡充值活动查询完成后，触发一次风控判断，命中风控则**抹掉本次返回的所有卡所有档位的赠品信息**（赠金置 0、清空赠品、打风控标记）。2026-07 把此逻辑从老的购物卡充值查询策略（QueryGiftCardRechargeInfoStrategy）抽出为公共 helper；**2026-11 重构为编排器三段式**，老策略的 checkAndPromotionRechargeInfoList 方法已整体删除，调用点改为 start/complete/cancel 编排。风控抹赠金的完整机制详见 shop-display 域 §17.4。

**编排器三段式（2026-11）** [core:代码分析 2026-11 RechargeRiskHelper.java:82-180,294-366; QueryGiftCardRechargeInfoStrategy.java:369-390]：

- **startRiskControl**（活动查询前判定模式）：escape 标记 RECHARGE_INFO_ESCAPE_RISK_CONTROL **最高优先跳过** > 全局开关 isQueryCSKPromotionRiskSwitch > 并行判定——请求 ext 功能标 RECHARGE_INFO_PARALLEL_RISK_CONTROL 或 DUCC queryRechargeInfoParallelRiskSwitch **任一开启即并行**；并行模式只用请求级+开卡信息构参不依赖活动结果，提交异常 fail-open 转跳过
- **completeRiskControl**（查询完成后汇合）：并行模式 future.get 依赖 RPC 自身超时；串行模式用活动结果补 price/riskScene/sceneTag 后调用
- **cancelRiskControl**（活动查询异常时取消任务），QueryGiftCardRechargeInfoStrategy 查询异常时取消后 rethrow
- checkAndEraseGift 保留为串行兼容入口（vendor 链路 QueryGiftCardRechargeInfoByVendorStrategy#176 仍用）
- 推荐链路：场景配置 parallelRechargeRiskControl=true 时向活动查询 extMap 透传并行风控功能标（默认 false，只决定功能标透传不覆盖 escape 最高优先级）

**2026-11 变化的语义细节**：

- riskScene 优先从 queryParam.activityType **正向推导**，缺失才走 (position,cardType) 反向索引（旧代码只有反向）
- 风控参数 sceneTag key 改用 ExpKeyConstants.SCENE_TAG
- eraseGiftAll **空档位活动也打 RISK_MARK**（旧代码首档 rechargeAmount 为 null 的活动跳过抹除标记）
- 抹除触发判定不变：仅当风控 RPC 明确返回不通过（data==FALSE）才抹赠金；data==null（风控语义不明）保守视为通过、**不抹**。异常兜底 catch(Throwable) 异常时不抹除（风控不可用≠风控失败）

[core:代码分析 RechargeRiskHelper.java; 2026-11 编排器化 #82-180,294-366; QueryGiftCardRechargeInfoStrategy.java#369-390 旧 checkAndPromotionRechargeInfoList 已删除]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#充值活动查询的风控抹赠金（RechargeRiskHelper，2026-07 抽为共用，2026-11 编排器化）` |
