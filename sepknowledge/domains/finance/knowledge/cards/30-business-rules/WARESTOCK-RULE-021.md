---
schema_version: 1
id: WARESTOCK-RULE-021
type: business-rule
title: 定时追加库存任务 — 整批校验语义
domain: ware-stock
tags:
- 商品库存
- 任一商品不合法
- 活动不存在
- 已终止
- 商品不属于该活动
- 商品定位信息不匹配
- ware-stock
- ware-stock-business-rules-021
summary: 任一商品不合法（活动不存在/已终止、商品不属于该活动、商品定位信息不匹配）整批拦截，不是部分成功；补充时间窗必须完整落在各活动的可兑时间内
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-business-rules-021
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 34
  legacy_end_line: 34
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 任一商品不合法（活动不存在/已终止、商品不属于该活动、商品定位信息不匹配）整批拦截，不是部分成功；补充时间窗必须完整落在各活动的可兑时间内
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定时追加库存任务 — 整批校验语义

## 定义
任一商品不合法（活动不存在/已终止、商品不属于该活动、商品定位信息不匹配）整批拦截，不是部分成功；补充时间窗必须完整落在各活动的可兑时间内

## 结构
| 定时追加库存任务 — 整批校验语义 | 任一商品不合法（活动不存在/已终止、商品不属于该活动、商品定位信息不匹配）**整批拦截**，不是部分成功；补充时间窗必须完整落在各活动的可兑时间内 | `[arch:jd-sep]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |
