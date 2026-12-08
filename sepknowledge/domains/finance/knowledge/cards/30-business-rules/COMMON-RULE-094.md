---
schema_version: 1
id: COMMON-RULE-094
type: business-rule
title: thinking-factors-generic · 分群类因子
domain: common
tags:
- thinking-factors-generic
- 分群类因子
- G1
- G2
- G3
- G4
- G5
- MS1
summary: 分群类因子
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#分群类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#分群类因子
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 80
  legacy_end_line: 98
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 分群类因子
  conclusion: 分群类因子
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 分群类因子

## 定义
分群类因子

## 结构
#### 分群类因子

当 PRD 中出现"新用户""老用户""人群""分群""标签"等概念时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| G1 | 定义标准 | "新人"是指从未兑换、从未登录、还是从未使用积分？各活动的新人定义是否独立？ | 定义歧义 |
| G2 | 判定系统 | 人群标从哪个系统获取？是积分商城主动查营销标签，还是上游传入？查询失败时当哪类处理？ | 数据来源不明 |
| G3 | 退出后身份 | 用户兑换后又退单，新人标是否变回？ | 用户身份跳变 |
| G4 | 分群互斥性 | 多个分群可以同时成立吗？一个用户同时命中多个活动时取哪个？ | 多群命中时逻辑冲突 |
| G5 | 边界 case | 用户在商详是新人、进兑换页变成非新人（刚兑过），结果怎么处理？身份在一次流程中变化时的处理逻辑？ | 研发自行判定 |

> **💡 G2 理想示例**：如果 PM 写了会长这样 —— "新人标从营销标签系统实时查，积分商城调用；查询超时则按非新人处理（保守降级，不误发新人权益）"。
> **💡 G3 理想示例**：如果 PM 写了会长这样 —— "用户完成首次兑换后新人标 T+1 更新为非新人；若该笔兑换退单，新人标不回滚（一旦兑过即非新人，不可逆）"。
>
> 🔗关联因子：G1↔G2（定义标准决定了需要哪个系统判定），G4↔MS1（分群互斥性与多策略互斥是同类），G5↔CROSS1（身份变化导致跨调用不一致）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#分群类因子` |
