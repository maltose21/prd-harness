---
schema_version: 1
id: COMMON-RULE-091
type: business-rule
title: thinking-factors-generic · 计算类因子
domain: common
tags:
- thinking-factors-generic
- 计算类因子
- C1
- C2
- C3
- C4
- C5
- C6
summary: 计算类因子
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#计算类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#计算类因子
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 19
  legacy_end_line: 38
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 计算类因子
  conclusion: 计算类因子
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 计算类因子

## 定义
计算类因子

## 结构
#### 计算类因子

当 PRD 中出现"计算""公式""比例""金额""积分价"等概念时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| C1 | 取整方式 | 积分抵扣金额计算后取整方式？积分与现金混付时各自取整？展示给用户时的取整方式？不同商品类型的取整规则是否一致？ | 研发实现与产品预期不一致 |
| C2 | 计算顺序 | 先算积分抵扣还是先算优惠？先做屏蔽过滤还是先算价格？顺序不同时结果是否有差异？ | 多步公式结果偏差 |
| C3 | 中间步骤精度 | 比例计算保留几位？中间取整后再代入下一步还是最后统一取整？多步公式中每步的精度损失是否可接受？ | 精度累积误差 |
| C4 | 展示精度 vs 计算精度 | 计算保留几位小数？用户看到的展示几位？积分价展示是否始终为整数？ | 前端展示与后端计算不匹配 |
| C5 | 零值处理 | 抵扣结果=0时：展示"0积分"还是不展示？金额=0（如全积分兑）时是否特殊处理？ | 用户看到无意义的零值 |
| C6 | 最小值约束 | 抵扣<最小单位时是否还展示？是否有保底兜底？ | 展示无意义的极小值 |
| C7 | 边界值验证 | 用一个中间值和一个边界值（区间上限、下限、恰好等于门槛）各走一遍公式，结果是否符合预期？ | 规则有歧义 |

> **💡 C1 理想示例**：如果 PM 写了会长这样 —— "积分抵扣金额 = 积分数 ÷ 兑换比例，结果向下取整到分；混付时现金部分 = 应付 - 积分抵扣，不再二次取整"。
>
> 🔗关联因子：C1↔C4（取整与展示精度必须配对确认），C5↔C6（零值与最小值是相邻边界），C1↔C3（取整方式影响中间精度）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#计算类因子` |
