---
schema_version: 1
id: CROSSMODULERULES-RULE-002
type: business-rule
title: cross-module-rules · 一、推荐域 → 充值域
domain: cross-module-rules
tags:
- 一
- 推荐域
- →
- 充值域
- cross-module-rules
- cross-module-rules:一、推荐域 → 充值域
summary: 一、推荐域 → 充值域 💡 XM-1/3/7（本节）及 XM-6/XM-8（见§四）是 thinking-factors CN6 写前跨系统对账闸 的卡中台具体实例——消费写类功能点遇到这些跨系统数值依赖时，对它们跑 CN6
  的四问（对账口径/不一致处置/校验位置/对不齐终态）。同 XM-9↔CN5 的关联方式。 X…
confidence: tentative
source_refs:
- knowledge/domain/cross-module-rules.md#一、推荐域 → 充值域
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: cross-module-rules:一、推荐域 → 充值域
  legacy_type: section
  legacy_path: domain/cross-module-rules.md
  legacy_line: 21
  legacy_end_line: 41
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一、推荐域 → 充值域
  conclusion: 一、推荐域 → 充值域 💡 XM-1/3/7（本节）及 XM-6/XM-8（见§四）是 thinking-factors CN6 写前跨系统对账闸 的卡中台具体实例——消费写类功能点遇到这些跨系统数值依赖时，对它们跑
    CN6 的四问（对账口径/不一致处置/校验位置/对不齐终态）。同 XM-9↔CN5 的关联方式。 X…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# cross-module-rules · 一、推荐域 → 充值域

## 定义
一、推荐域 → 充值域 💡 XM-1/3/7（本节）及 XM-6/XM-8（见§四）是 thinking-factors CN6 写前跨系统对账闸 的卡中台具体实例——消费写类功能点遇到这些跨系统数值依赖时，对它们跑 CN6 的四问（对账口径/不一致处置/校验位置/对不齐终态）。同 XM-9↔CN5 的关联方式。 X…

## 结构
#### 一、推荐域 → 充值域

> 💡 XM-1/3/7（本节）及 XM-6/XM-8（见§四）是 thinking-factors **CN6 写前跨系统对账闸**的卡中台具体实例——消费写类功能点遇到这些跨系统数值依赖时，对它们跑 CN6 的四问（对账口径/不一致处置/校验位置/对不齐终态）。同 XM-9↔CN5 的关联方式。

##### XM-1 档位金额合法性
推荐域推出的充值金额必须在充值域（礼品卡系统）允许的范围内。
- 固定档位：由激励系统配置，天然合法
- 贴边档位：有上下限区间约束，需确认区间是否与礼品卡系统一致
- 算法档位：外部AI返回，需校验是否在合法范围内
- ⚠️ [需确认:研发] 礼品卡系统的单笔充值金额上下限？推荐域是否校验？

##### XM-3 活动类型映射一致性
推荐域的推荐场景标识与充值域的活动类型必须一一对应。新增卡种时必须在两个模块同时配置。

##### XM-7 预占库存时序风险
推荐域查档位（只读）→ 用户决策时间窗口 → 充值域预占库存（写入）。
- 风险：推荐时有库存，充值时无库存
- ⚠️ [需确认:研发] 预占失败时降级策略？

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/cross-module-rules.md#一、推荐域 → 充值域` |
