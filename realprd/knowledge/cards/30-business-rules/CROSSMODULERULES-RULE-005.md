---
schema_version: 1
id: CROSSMODULERULES-RULE-005
type: business-rule
title: cross-module-rules · 四、跨模块共享概念一致性
domain: cross-module-rules
tags:
- 四
- 跨模块共享概念一致性
- cross-module-rules
- cross-module-rules:四、跨模块共享概念一致性
summary: 四、跨模块共享概念一致性 XM-8 新人标校验的模块边界 - 推荐域负责校验新人标（调营销标签系统） - 充值域和饭卡域知识库中无新人标相关记录 - ⚠️ [需确认:研发] 充值域是否信任推荐域已校验的结果？推荐→充值间用户身份变化怎么处理？
  XM-6 提单校验 → 充值执行的信任链 推荐域完成提单校验（E卡按规则I…
confidence: tentative
source_refs:
- knowledge/domain/cross-module-rules.md#四、跨模块共享概念一致性
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: cross-module-rules:四、跨模块共享概念一致性
  legacy_type: section
  legacy_path: domain/cross-module-rules.md
  legacy_line: 64
  legacy_end_line: 76
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 四、跨模块共享概念一致性
  conclusion: 四、跨模块共享概念一致性 XM-8 新人标校验的模块边界 - 推荐域负责校验新人标（调营销标签系统） - 充值域和饭卡域知识库中无新人标相关记录 - ⚠️ [需确认:研发] 充值域是否信任推荐域已校验的结果？推荐→充值间用户身份变化怎么处理？
    XM-6 提单校验 → 充值执行的信任链 推荐域完成提单校验（E卡按规则I…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# cross-module-rules · 四、跨模块共享概念一致性

## 定义
四、跨模块共享概念一致性 XM-8 新人标校验的模块边界 - 推荐域负责校验新人标（调营销标签系统） - 充值域和饭卡域知识库中无新人标相关记录 - ⚠️ [需确认:研发] 充值域是否信任推荐域已校验的结果？推荐→充值间用户身份变化怎么处理？ XM-6 提单校验 → 充值执行的信任链 推荐域完成提单校验（E卡按规则I…

## 结构
#### 四、跨模块共享概念一致性

##### XM-8 新人标校验的模块边界
- 推荐域负责校验新人标（调营销标签系统）
- 充值域和饭卡域知识库中无新人标相关记录
- ⚠️ [需确认:研发] 充值域是否信任推荐域已校验的结果？推荐→充值间用户身份变化怎么处理？

##### XM-6 提单校验 → 充值执行的信任链
推荐域完成提单校验（E卡按规则ID/购物卡按金额匹配）后，充值域是否直接执行？
- ⚠️ [需确认:研发] 充值域是否有独立的二次校验？

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/cross-module-rules.md#四、跨模块共享概念一致性` |
