---
schema_version: 1
id: EXCHANGE-RULE-058
type: business-rule
title: 兑换方向是「用户 → 新架构 → 老架构」
domain: exchange
tags:
- 兑换
- 入口统一是老架构平台枢纽
- 请求按双判断链分流
- 新路径按
- businessType
- exchange
- exchange-common-risks-001
summary: 兑换入口统一是老架构平台枢纽；请求按双判断链分流：新路径按 businessType 白名单+活动商品黑名单兜底、旧路径按 activityWareId 白名单——白名单外由老架构自处理（约34步硬编排），白名单内才转发新架构兑换引擎
confidence: tentative
source_refs:
- applications/exchange/knowledge/common-risks.md#认知陷阱（旧认知已被代码验证纠正）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-common-risks-001
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/common-risks.md
  legacy_line: 21
  legacy_end_line: 21
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 认知陷阱（旧认知已被代码验证纠正）
  conclusion: 兑换入口统一是老架构平台枢纽；请求按双判断链分流：新路径按 businessType 白名单+活动商品黑名单兜底、旧路径按 activityWareId 白名单——白名单外由老架构自处理（约34步硬编排），白名单内才转发新架构兑换引擎
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换方向是「用户 → 新架构 → 老架构」

## 定义
兑换入口统一是老架构平台枢纽；请求按双判断链分流：新路径按 businessType 白名单+活动商品黑名单兜底、旧路径按 activityWareId 白名单——白名单外由老架构自处理（约34步硬编排），白名单内才转发新架构兑换引擎

## 结构
| 兑换方向是「用户 → 新架构 → 老架构」 | 兑换**入口统一是老架构平台枢纽**；请求按双判断链分流：新路径按 businessType 白名单+活动商品黑名单兜底、旧路径按 activityWareId 白名单——白名单外由老架构自处理（约34步硬编排），白名单内才转发新架构兑换引擎 | 任何兑换需求的起点都落在老架构入口，新架构只承接白名单内的下单；判断改动落点先看走哪条判断链、是否命中名单 | `[arch:jd-sep]` 入口 / `[arch:both]` 整体 [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/common-risks.md#认知陷阱（旧认知已被代码验证纠正）` |
