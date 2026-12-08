---
schema_version: 1
id: RECOMMENDATION-RULE-014
type: business-rule
title: recommendation · doDecideCalMode…
domain: recommendation
tags:
- doDecideCalMode
- 试金石实验分流
- 算法档位
- vs
- 固定档位
- recommendation
- recommendation:doDecideCalMode 试金石实验分流（算法档位 vs 固定档位）
summary: doDecideCalMode 试金石实验分流（算法档位 vs 固定档位） 决定本次推档"用算法/贴边还是固定档位"的核心分流方法。仅 ShoppingCardRechargeInfoStrategy 和 ShoppingCardRechargeInfoCheckStrategy
  调用。 2026-11 重写为双分支…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#doDecideCalMode 试金石实验分流（算法档位 vs 固定档位）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:doDecideCalMode 试金石实验分流（算法档位 vs 固定档位）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 363
  legacy_end_line: 390
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: doDecideCalMode 试金石实验分流（算法档位 vs 固定档位）
  conclusion: doDecideCalMode 试金石实验分流（算法档位 vs 固定档位） 决定本次推档"用算法/贴边还是固定档位"的核心分流方法。仅 ShoppingCardRechargeInfoStrategy 和 ShoppingCardRechargeInfoCheckStrategy
    调用。 2026-11 重写为双分支…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · doDecideCalMode…

## 定义
doDecideCalMode 试金石实验分流（算法档位 vs 固定档位） 决定本次推档"用算法/贴边还是固定档位"的核心分流方法。仅 ShoppingCardRechargeInfoStrategy 和 ShoppingCardRechargeInfoCheckStrategy 调用。 2026-11 重写为双分支…

## 结构
#### doDecideCalMode 试金石实验分流（算法档位 vs 固定档位）

> 决定本次推档"用算法/贴边还是固定档位"的核心分流方法。仅 `ShoppingCardRechargeInfoStrategy` 和 `ShoppingCardRechargeInfoCheckStrategy` 调用。**2026-11 重写为双分支**。

**前置闸门**：`config.getSupportAlgorithm() != true` 直接返回——该场景不支持算法档位，全部走固定档位 [core:代码 #3282-3284]。**2026-11 新增前置短路：activityTypeCardSuitBalanceVoMap 为空直接 return（旧代码无此判断）** [core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:3470-3600]

**双分支（2026-11）** [core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:3470-3600,3643; ShoppingCardRecommendTouchstoneConfig.java:25-28; ActivityRechargeFlagConfig.java:22-30; RechargeCalFlags.java:23-31]：

- **新分支 doDecideCalModeWithFlagConfig**（配置了 `actTypeFlagConfigMap`，按活动类型，元素 ActivityRechargeFlagConfig=defaultFlags+calModeFlags Map<calMode,RechargeCalFlags>）：实验命中优先取该分组 calModeFlags，未命中/缺配回退活动 defaultFlags；**三标 calWithTargetVersion / needQueryAlgorithmRechargeInfo / needValidValidNewUser 独立配置**，任一 true 汇总到请求级且不覆盖已有 true。与旧行为差异：flagConfig 场景下实验**未命中仍会按 defaultFlags 开三标**并可回退活动默认版本（旧逻辑配置缺失是整体不分流）
- **旧分支 doDecideCalModeLegacy**（未配置 actTypeFlagConfigMap）：保持旧『实验命中→三标同时置 true』
- resolveExperiment 细分六类失败原因（未配置实验/参数key缺失/实验版本映射缺失/实验查询失败或未命中/实验组未映射计算模式/计算模式未映射版本）；实验查询异常仅影响该活动，queryExperimentGroup catch Throwable 返回 failureGroup（新规则 null 保留故障语义不误用组0）；版本统一写 model.setTargetCalVersion

**旧行为（Legacy 分支，快照 43de5317c 时期描述，保留供对照）**——配置缺失（实验名映射/场景计算模式映射/计算方法映射任一为空）→ 整体不分流，走默认；命中实验时三个开关同时置 true：calWithTargetVersion（用实验选出的版本计算）、needValidNewUser（触发新人标校验）、needQueryAlgorithmRechargeInfo（向激励/礼品卡侧追加查询算法档位）。

> **回答 BRD 时不能再断言『命中实验必查新人标』**——三标现已是每活动独立配置项而非固定副作用。

**实验选了算法版本但仍回退默认的兜底**（`checkNeedUseDefaultVersion`，语义 2026-11 未变）：

- 非算法场景（needQueryAlgorithmRechargeInfo≠true）→ 不回退
- 活动属于"新人活动/加榜活动"（`NEED_USE_DEFAULT_CAL_MODE_SCENE=[4,5]`）→ 强制回退默认版本
- 活动实际不含算法档位（`getAlgorithmPrice` 为空）→ 回退默认版本

即：**试金石实验决定"想用哪个版本"，但运行时若活动无算法档位或属新人/加榜场景，会被强制拉回默认固定版本**。注意：E卡即买即用被 overrideVersionForEcardJmjy 强制 V20 发生在该回退判定之后，**该回退对 E卡即买即用场景失效**。

[core:代码分析 CommonRechargeInfoServiceImpl.java#3258-3338；2026-11 重写 #3470-3669]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#doDecideCalMode 试金石实验分流（算法档位 vs 固定档位）` |
