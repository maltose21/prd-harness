---
schema_version: 1
id: FINANCE-RULE-564
type: business-rule
title: requirement-type-spines · 拆分轴也按类型…
domain: finance
tags:
- requirement-type-spines
- 拆分轴也按类型选（Step 1）
- finance
- finance:requirement-type-spines.md#拆分轴也按类型选（Step 1）
summary: 拆分轴也按类型选（Step 1）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#拆分轴也按类型选（Step 1）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#拆分轴也按类型选（Step 1）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 171
  legacy_end_line: 187
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 拆分轴也按类型选（Step 1）
  conclusion: 拆分轴也按类型选（Step 1）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 拆分轴也按类型…

## 定义
拆分轴也按类型选（Step 1）

## 结构
##### 拆分轴也按类型选（Step 1）
功能点拆分维度不是固定的"场景×人群"：
| 主类型 | 主拆分轴 | 举例 |
|--------|---------|------|
| 决策类 | 调用场景 × 用户分群 | 兑换页新人/商详新人/兑换页老用户/商详老用户 |
| 决策类(配置型) | 配置项 × 三层下放 | 运费配置/库存归还配置/限购配置（man配→shop漏出→C端分支）|
| 决策类(运营操作) | **状态 × 操作准入矩阵** | 活动审批态(驳回/审批中/已上线) × 操作(删/增/改商品) |
| 状态流转类 | 生命周期阶段 / 触发来源 | 兑换：提交/预占/扣减/履约；退单：用户主动/超时/过期mq |
| 消费写类 | 操作枚举 | 查/选/提交/扣减/回滚 |
| 改单类(AMEND) | 可改要素 × 履约状态 | 改地址/改时间 × 待出库/已拣货 |
| 展示聚合类 | 展示位 × 数据维度 | 商品列表/订单明细/活动楼层 |
| 转移变体 | 操作枚举 | 转赠/收礼/退回/过期退回（如适用） |

> **运营操作类需求（后台删/改/审批商品）注意**：表面是 CRUD 配置，但常是"本地配置+下游系统(促销/库存/限购)多步非原子操作"——**易漏 COMP1 补偿链路**（删除以谁为准、最终一致性）。运营操作删除/修改也要扫 COMP1 + E8 错误码白名单 + 状态×操作准入矩阵。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#拆分轴也按类型选（Step 1）` |
