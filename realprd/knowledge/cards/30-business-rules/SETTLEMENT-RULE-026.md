---
schema_version: 1
id: SETTLEMENT-RULE-026
type: business-rule
title: settlement · 需求分析必确认维度
domain: settlement
tags:
- 需求分析必确认维度
- settlement
- settlement:需求分析必确认维度
summary: 需求分析必确认维度 任何涉及结算域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。 如果 BRD 未提及某维度，生成 [产品] 追问。 维度 可选值 判断依据 不确认的后果 --- ------ --------
  --------- ------------- SD1 涉及卡类型 E卡 / 品类卡（超市/…
confidence: tentative
source_refs:
- knowledge/product-facts/settlement.md#需求分析必确认维度
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:需求分析必确认维度
  legacy_type: section
  legacy_path: product-facts/settlement.md
  legacy_line: 52
  legacy_end_line: 64
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 需求分析必确认维度
  conclusion: 需求分析必确认维度 任何涉及结算域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。 如果 BRD 未提及某维度，生成 [产品] 追问。 维度 可选值 判断依据 不确认的后果 --- ------ --------
    --------- ------------- SD1 涉及卡类型 E卡 / 品类卡（超市/…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 需求分析必确认维度

## 定义
需求分析必确认维度 任何涉及结算域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。 如果 BRD 未提及某维度，生成 [产品] 追问。 维度 可选值 判断依据 不确认的后果 --- ------ -------- --------- ------------- SD1 涉及卡类型 E卡 / 品类卡（超市/…

## 结构
#### 需求分析必确认维度

> 任何涉及结算域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。
> 如果 BRD 未提及某维度，生成 [产品] 追问。

| # | 维度 | 可选值 | 判断依据 | 不确认的后果 |
|---|------|--------|---------|-------------|
| SD1 | 涉及卡类型 | E卡 / 品类卡（超市/时尚/外卖/健康/家装/图书）/ 品牌卡 / 全部 | 不同卡类型走不同策略路由，抵扣优先级规则不同 | 混淆策略路由，遗漏分摊逻辑差异 |
| SD2 | 操作环节 | 查卡 / 勾选试算 / 使用扣减 / 回滚 / 全流程 | 各环节调用链和关注点不同 | 遗漏环节或混淆正向/逆向 |
| SD3 | 混合结算 | 是否涉及多卡类型同时使用？ | 混合结算有复杂的分摊和费用项逻辑 | 遗漏分摊规则或费用项处理 |
| SD4 | 接口版本 | 非混合（VirtualCardExportService）/ 混合（VirtualCardService） | 两套接口并存，能力范围不同 | 写错接口上下文 |
| SD5 | 正向/逆向 | 正向（提单扣减）/ 回滚（提单失败同步回滚）/ 退款（订单取消） | 退款不经过卡中台（走聚宝盆），回滚才是卡中台职责 | 把退款需求错误归入卡中台 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/settlement.md#需求分析必确认维度` |
