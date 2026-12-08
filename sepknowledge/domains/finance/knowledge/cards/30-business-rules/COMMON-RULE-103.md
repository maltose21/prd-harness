---
schema_version: 1
id: COMMON-RULE-103
type: business-rule
title: thinking-factors-generic · Top 因子…
domain: common
tags:
- thinking-factors-generic
- Top 因子关联对
- C1
- C4
- C5
- C6
- E3
- F1
summary: Top 因子关联对
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#Top 因子关联对
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#Top 因子关联对
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 290
  legacy_end_line: 309
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: Top 因子关联对
  conclusion: Top 因子关联对
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · Top 因子…

## 定义
Top 因子关联对

## 结构
#### Top 因子关联对

> 关联对的关联逻辑领域通用；"典型 PRD 场景"列可在后续 `/extract-thinking` 时补积分商城实例。

| 关联对 | 关联原因 |
|--------|---------|
| **C1↔C4** 取整方式↔展示精度 | 计算取整和展示取整经常不同，必须同时确认 |
| **S2↔P1** 比较方向↔值域范围 | 选取方向受限于配置的区间上下限 |
| **G1↔G2** 定义标准↔判定系统 | 人群定义决定需要哪个系统的标签 |
| **TR6↔F1** 调用方信息完整度↔屏蔽规则 | 信息不全时哪些屏蔽规则需跳过 |
| **CROSS1↔MS3** 跨调用一致性↔策略切换 | 策略切换是跨调用不一致的主因 |
| **E3↔SM1** 回滚范围↔状态机完整性 | 回滚到哪一步取决于当前中间状态 |
| **S4↔S5** 无匹配处理↔选取变体 | 级联降级型和比较选最优型的无匹配行为不同 |
| **C5↔C6** 零值处理↔最小值约束 | 零值和极小值是相邻边界，经常一起定义 |
| **VT1↔P1** 实体类型分叉↔值域范围 | 不同类型的配置经常不同 |
| **G5↔CROSS1** 分群边界case↔跨调用一致性 | 用户身份跨调用变化导致不一致 |

---

> **因子模块映射表、积累方式（全因子汇总）见 `domains/finance/knowledge/thinking-factors.md`（统一索引在 `domains/finance/knowledge/factor-index.md`）。**

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#Top 因子关联对` |
