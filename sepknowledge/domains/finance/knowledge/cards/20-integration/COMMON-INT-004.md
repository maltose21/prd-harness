---
schema_version: 1
id: COMMON-INT-004
type: integration
title: thinking-patterns-framework · M1:…
domain: common
tags:
- thinking-patterns-framework
- 'M1: 按调用场景独立拆分'
- common
- 'common:thinking-patterns-framework.md#M1: 按调用场景独立拆分'
summary: 'M1: 按调用场景独立拆分'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M1: 按调用场景独立拆分'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M1: 按调用场景独立拆分'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 44
  legacy_end_line: 61
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M1:…

## 定义
M1: 按调用场景独立拆分

## 结构
##### M1: 按调用场景独立拆分

**触发**：同一能力在多个入口（商品详情/兑换页/购物车/活动页）有差异

**PM 应展开**：
- 每个场景的调用方是谁？
- 每个场景能获取的上下文信息有何差异？（信息完整度不同→校验范围不同）
- 同一规则在不同场景的参数取值有何不同？
- 场景间是否有"接力"关系？

**颗粒度标准**：即使 90% 相同也独立写完整规则，差异参数括号标注。不写"同上"。

**生成时自问**：这个功能从几个入口触发？每个入口的信息丰富度一样吗？

**实践发现**：PM 有两种拆分方式——"按入口拆"（商详章节/兑换章节）和"按输出形态拆"。二者可组合使用。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M1: 按调用场景独立拆分` |
