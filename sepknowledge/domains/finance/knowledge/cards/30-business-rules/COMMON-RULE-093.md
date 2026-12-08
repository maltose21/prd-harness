---
schema_version: 1
id: COMMON-RULE-093
type: business-rule
title: thinking-factors-generic · 配置类因子
domain: common
tags:
- thinking-factors-generic
- 配置类因子
- C7
- P1
- P2
- P3
- P4
- P5
summary: 配置类因子
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#配置类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#配置类因子
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 57
  legacy_end_line: 79
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 配置类因子
  conclusion: 配置类因子
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 配置类因子

## 定义
配置类因子

## 结构
#### 配置类因子

当 PRD 中出现"配置""参数""设置""范围""上限""下限"等概念时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| P1 | 值域范围 | 限购数量的最小/最大值？不同商品类型是否不同？积分门槛的上下限？ | 配置了不合理的值 |
| P2 | 精度 | 比例支持几位小数？积分价是否必须为整数？ | 配置精度超出系统支持 |
| P3 | 边界值是否允许 | 区间边界值（恰好等于上下限）是否允许？比例=0% 是否允许配置？ | 退化为无效配置 |
| P4 | 最大条目数 | 一个活动最多配几个商品？一个商品最多配几个权益档？ | 无限制导致性能问题 |
| P5 | 修改后生效方式 | 活动配置修改后：已加车未提交的怎么办？已进入兑换流程的是否受影响？ | 修改后用户看到不一致 |
| P6 | 可编辑范围 | 活动上线后：积分价可改吗？库存可改吗？需要先暂停活动才能改吗？ | 运营误改关键参数 |
| P7 | 路由规则 | 同一入口按什么维度路由到不同策略（商品类型？场景？人群？）？路由条件变更时已进入某策略的用户怎么办？是否需要"先改配置再上线"？ | 路由混乱 |

> **💡 P1 理想示例**：如果 PM 写了会长这样 —— "限购数量配置区间 [1,99]，0 视为不限购；超出区间配置保存时校验拦截"。
> **💡 P7 理想示例**：如果 PM 写了会长这样 —— "活动切换：先改配置再上线，已进入兑换流程的订单走原配置直至终态"。
>
> 🔗关联因子：P1↔C7（区间边界值需要用边界验证走一遍），P1↔S2（区间决定了选取方向的可选空间），P5↔CROSS1（配置变更可能导致跨调用不一致）

> **P8-11（配置三层下放 man→shop→C / 历史配置空值兼容 / 校验时机选择 / C端可调参数）见 `domains/finance/knowledge/thinking-factors.md`。**

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#配置类因子` |
