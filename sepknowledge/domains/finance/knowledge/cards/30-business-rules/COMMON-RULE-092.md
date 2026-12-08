---
schema_version: 1
id: COMMON-RULE-092
type: business-rule
title: thinking-factors-generic · 选取类因子
domain: common
tags:
- thinking-factors-generic
- 选取类因子
- C1
- S1
- S2
- S3
- S4
- S5
summary: 选取类因子
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#选取类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#选取类因子
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 39
  legacy_end_line: 56
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 选取类因子
  conclusion: 选取类因子
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 选取类因子

## 定义
选取类因子

## 结构
#### 选取类因子

当 PRD 中出现"选取""排序""最优""比较""优先"等概念时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| S1 | 比较字段 | 选"最优权益/优惠"时比的是抵扣额、折扣力度、还是到手价？多个可用时比什么？ | 研发自行决定比较逻辑 |
| S2 | 比较方向 | "取最接近"是向上还是向下取最近？"取最优"是取最大还是最小？ | 推荐结果与预期相反 |
| S3 | 并列处理 | 多个候选完全相同时取哪个？是取第一个、随机、还是有其他规则？ | 每次返回不同结果（不稳定） |
| S4 | 无匹配处理 | 所有候选都不满足条件时：不推？降级兜底？给调用方返回什么？ | 用户看到空结果无提示 |
| S5 | 选取变体 | 是"所有候选中选最优"（比较型）还是"先A→再B→都没有则不推"（级联降级型）？两种逻辑的输入输出是否一致？ | 混淆两种逻辑 |

> **💡 S3 理想示例**（PM 系统性盲区，最易漏）：如果 PM 写了会长这样 —— "当多个权益的抵扣额相同时，取折扣力度更高的一个；力度也相同时，取活动ID较小的（先创建优先，保证稳定）"。
>
> 🔗关联因子：S1↔S2（比什么+往哪个方向比必须同时确认），S4↔S5（无匹配处理取决于选取变体类型），S1↔C1（比较字段的计算涉及取整）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#选取类因子` |
