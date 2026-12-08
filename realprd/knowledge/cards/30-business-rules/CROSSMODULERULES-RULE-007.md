---
schema_version: 1
id: CROSSMODULERULES-RULE-007
type: business-rule
title: cross-module-rules · 六、逆向退款边界
domain: cross-module-rules
tags:
- 六
- 逆向退款边界
- cross-module-rules
- cross-module-rules:六、逆向退款边界
summary: 六、逆向退款边界 XM-9 逆向退款不经过卡中台 逆向退款由聚宝盆退款系统直接与底层资产系统（礼品卡系统/红包系统）交互， 卡中台不参与退款流程 。 - 若 PRD 涉及退卡/退款需求，需标注此边界 - 退款后卡中台的状态（如推荐记录、充值订单状态）是否需要同步更新？
  ⚠️ [需确认:研发] - 与 thinking…
confidence: tentative
source_refs:
- knowledge/domain/cross-module-rules.md#六、逆向退款边界
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: cross-module-rules:六、逆向退款边界
  legacy_type: section
  legacy_path: domain/cross-module-rules.md
  legacy_line: 93
  legacy_end_line: 99
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 六、逆向退款边界
  conclusion: 六、逆向退款边界 XM-9 逆向退款不经过卡中台 逆向退款由聚宝盆退款系统直接与底层资产系统（礼品卡系统/红包系统）交互， 卡中台不参与退款流程 。 - 若 PRD 涉及退卡/退款需求，需标注此边界 - 退款后卡中台的状态（如推荐记录、充值订单状态）是否需要同步更新？
    ⚠️ [需确认:研发] - 与 thinking…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# cross-module-rules · 六、逆向退款边界

## 定义
六、逆向退款边界 XM-9 逆向退款不经过卡中台 逆向退款由聚宝盆退款系统直接与底层资产系统（礼品卡系统/红包系统）交互， 卡中台不参与退款流程 。 - 若 PRD 涉及退卡/退款需求，需标注此边界 - 退款后卡中台的状态（如推荐记录、充值订单状态）是否需要同步更新？ ⚠️ [需确认:研发] - 与 thinking…

## 结构
#### 六、逆向退款边界

##### XM-9 逆向退款不经过卡中台
逆向退款由聚宝盆退款系统直接与底层资产系统（礼品卡系统/红包系统）交互，**卡中台不参与退款流程**。
- 若 PRD 涉及退卡/退款需求，需标注此边界
- 退款后卡中台的状态（如推荐记录、充值订单状态）是否需要同步更新？ ⚠️ [需确认:研发]
- 与 thinking-factors E3(回滚范围)、SM3(终态定义)、G3(退出后身份) 关联

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/cross-module-rules.md#六、逆向退款边界` |
