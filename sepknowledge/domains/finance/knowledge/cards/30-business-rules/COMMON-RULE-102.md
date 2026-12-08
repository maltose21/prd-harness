---
schema_version: 1
id: COMMON-RULE-102
type: business-rule
title: thinking-factors-generic · 补偿类因子（…
domain: common
tags:
- thinking-factors-generic
- 补偿类因子（非原子多步操作/多系统协同写
- COMP1
- COMP2
- COMP3
- common
- common:thinking-factors-generic.md#补偿类因子（非原子多步操作/多系统协同写/异步流程）
summary: 补偿类因子（非原子多步操作/多系统协同写/异步流程）
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#补偿类因子（非原子多步操作/多系统协同写/异步流程）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#补偿类因子（非原子多步操作/多系统协同写/异步流程）
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 277
  legacy_end_line: 289
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 补偿类因子（非原子多步操作/多系统协同写/异步流程）
  conclusion: 补偿类因子（非原子多步操作/多系统协同写/异步流程）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 补偿类因子（…

## 定义
补偿类因子（非原子多步操作/多系统协同写/异步流程）

## 结构
#### 补偿类因子（非原子多步操作/多系统协同写/异步流程）

> 当 PRD 涉及"非原子的多步操作""多系统协同写操作""异步流程"时，逐项确认。
> ⚠️ **不止兑换写**：运营后台的删除/修改（删活动商品=本地配置+促销系统+库存+限购多步）也是多系统非原子操作，**最易漏 COMP**——因为它"看起来是 CRUD 配置"而非"资产写"。删除/修改类需求必扫本族。

| # | 因子项 | 追问形式 | 不确认后果 |
|---|--------|---------|-----------|
| COMP1 | 补偿链路设计 | 每个中间失败点需回滚/补偿哪些已执行步骤？补偿顺序？补偿本身失败怎么办（二次补偿/人工）？**删除类：本地删了但下游(促销/库存)没删怎么办，以谁为最终真相源？** | 部分成功导致数据不一致（本地与下游镜像不一致）|
| COMP2 | 补偿时效 | 失败后多久触发补偿？立即还是异步延迟？补偿有超时限制吗？ | 用户长时间看到中间状态 |
| COMP3 | 补偿可见性 | 补偿过程中用户看到什么状态？补偿完成后是否通知？ | 用户困惑为什么资产状态变了 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#补偿类因子（非原子多步操作/多系统协同写/异步流程）` |
