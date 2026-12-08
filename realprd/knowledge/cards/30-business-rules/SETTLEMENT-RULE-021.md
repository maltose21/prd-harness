---
schema_version: 1
id: SETTLEMENT-RULE-021
type: business-rule
title: settlement · 21. 2026-11 同步漏检补充（核…
domain: settlement
tags:
- '21.'
- 2026-11
- 同步漏检补充
- 核查员发现
- settlement
- settlement:21. 2026-11 同步漏检补充（核查员发现）
summary: 21. 2026-11 同步漏检补充（核查员发现） - 月卡代我充推荐链也走新计次口径 ：CommonRechargeInfoServiceImpl（L3012-3027）同样调用 MonthlyCardUsageCalculator，且以
  totalCount 判定"余额直用"（availableBalance =…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#21. 2026-11 同步漏检补充（核查员发现）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:21. 2026-11 同步漏检补充（核查员发现）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 379
  legacy_end_line: 384
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 21. 2026-11 同步漏检补充（核查员发现）
  conclusion: 21. 2026-11 同步漏检补充（核查员发现） - 月卡代我充推荐链也走新计次口径 ：CommonRechargeInfoServiceImpl（L3012-3027）同样调用 MonthlyCardUsageCalculator，且以
    totalCount 判定"余额直用"（availableBalance =…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 21. 2026-11 同步漏检补充（核…

## 定义
21. 2026-11 同步漏检补充（核查员发现） - 月卡代我充推荐链也走新计次口径 ：CommonRechargeInfoServiceImpl（L3012-3027）同样调用 MonthlyCardUsageCalculator，且以 totalCount 判定"余额直用"（availableBalance =…

## 结构
#### 21. 2026-11 同步漏检补充（核查员发现）

- **月卡代我充推荐链也走新计次口径**：CommonRechargeInfoServiceImpl（L3012-3027）同样调用 MonthlyCardUsageCalculator，且以 totalCount 判定"余额直用"（availableBalance>=totalCount 则全部 mid 走余额直用）——见 §4.6"双入口"。[core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java L3012-3027]
- **查卡挂赠金 memberId null 防御**：QueryGiftCardStrategy 查卡挂赠金处新增 memberId null 防御——下游返回 memberId 为 null 的卡不再触发赠金 Map 查找，防 NPE 的行为微变。[core:代码分析 2026-11 QueryGiftCardStrategy.java L442]
- **促销基础信息查询透传 UserInfo**：MyGiftCardServiceRpcImpl.getPromotionBasicInfo 新增透传 UserInfo（pin/用户等级/积分/标签/扩展map）给促销服务，结算链促销 token 预占的入参现状有变。[core:代码分析 2026-11 MyGiftCardServiceRpcImpl.java L1183-1186,1319-1332]
- 以下漏检条目属充值域（共享文件 MyGiftCardServiceRpcImpl / MonthlyCardHelper，主归属 recharge 与 meal-card，settlement 不展开）：①充值档位类型请求集合由 {1,2,3} 扩为含 type=4（动态固定金额档，L397-400,418-421）；②E卡即买即用赠金信息新增 8 个上浮策略字段透传（L1288-1296）；③"默认全量勾选月卡档位"判定（DUCC defaultSelectMonthlyRechargePrice 或功能标+一单回本即全量纳入勾选试算，MonthlyCardHelper L50-64，详见 core/meal-card.md）。[core:代码分析 2026-11 MyGiftCardServiceRpcImpl.java L397-400,418-421,1288-1296; MonthlyCardHelper.java L50-64]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#21. 2026-11 同步漏检补充（核查员发现）` |
