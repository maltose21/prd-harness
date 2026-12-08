---
schema_version: 1
id: COMMON-RULE-136
type: business-rule
title: thinking-patterns-framework · 展示聚…
domain: common
tags:
- thinking-patterns-framework
- 展示聚合类输出范式
- common
- common:thinking-patterns-framework.md#展示聚合类输出范式
summary: 展示聚合类输出范式
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#展示聚合类输出范式
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#展示聚合类输出范式
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 428
  legacy_end_line: 439
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 展示聚合类输出范式
  conclusion: 展示聚合类输出范式
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 展示聚…

## 定义
展示聚合类输出范式

## 结构
##### 展示聚合类输出范式

❌ **坏**（"返回商品列表"，来源/降级缺失）：
> 查询返回用户可兑商品列表，包含库存、积分价。

✅ **好**（字段来源表+降级矩阵）：
> | 字段 | 来源 | 透传/加工 |
> |------|------|----------|
> | 库存 | 积分商城自管(STK族) | 本系统(jd-sep为主+分片) |
> | 积分价 | 活动配置 | 加工(原价×折扣) |
> 排序：可兑在前。空态："暂无可兑商品"。部分源失败：展示已得+"部分加载失败"提示。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#展示聚合类输出范式` |
