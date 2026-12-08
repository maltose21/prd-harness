---
schema_version: 1
id: COMMON-INT-003
type: integration
title: thinking-factors-generic · 跨调用类因子
domain: common
tags:
- thinking-factors-generic
- 跨调用类因子
- F1
- MS3
- P1
- TR6
- common
- common:thinking-factors-generic.md#跨调用类因子
summary: 跨调用类因子
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#跨调用类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#跨调用类因子
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 215
  legacy_end_line: 231
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 跨调用类因子

## 定义
跨调用类因子

## 结构
#### 跨调用类因子

当 PRD 涉及"多阶段调用""上下游传递""二次校验"等跨调用场景时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| CROSS1 | 跨调用结果一致性 | 商详展示了价格A，兑换页二次校验算出价格B —— 提示"价格已变更"？静默用B？还是仍用A？ | 用户在兑换页看到和商详不同的结果 |
| VT1 | 实体类型分叉 | 不同商品类型（实物/虚拟/权益/卡券）的规则差异矩阵是什么？哪些规则通用、哪些类型特有？ | 混写多类型规则导致研发逻辑混乱 |
| F1 | 屏蔽/过滤规则 | 屏蔽条件清单（已下架/区域限制/限购达上限/风控）是否完整？屏蔽粒度：整单还是单SKU？屏蔽后降级：不展示 vs 展示但不可兑 vs 返回空？ | 屏蔽范围不清导致误屏蔽或漏屏蔽 |

> **💡 CROSS1 理想示例**：如果 PM 写了会长这样 —— "商详展示积分价后用户进兑换页，兑换页二次校验若价格已变（活动调整），提示'商品信息已更新'并展示新价，不静默替换"。
> **💡 VT1 理想示例**：如果 PM 写了会长这样 —— "实物商品需收货地址+走物流；虚拟商品直接发放无地址；权益类发放到账户。三类的提交字段和履约路径写成差异矩阵"。
>
> 🔗关联因子：CROSS1↔MS3（跨调用不一致往往由策略切换引起），VT1↔P1（不同类型的配置范围可能不同），F1↔TR6（屏蔽规则和调用方信息完整度相关）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#跨调用类因子` |
