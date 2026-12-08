---
schema_version: 1
id: FINANCE-RULE-521
type: business-rule
title: gap-judgment
domain: finance
tags:
- gap-judgment
- 判定
- 现状撑不撑得住诉求
- 要不要设计
- 的判据
- 这篇是干什么的
- 需求处理链
- 判定闸门
summary: gap 判定：现状撑不撑得住诉求（判"要不要设计"的判据） 这篇是干什么的 ：需求处理链 ②判定闸门 的判据。extract 提取出需求点后，对每个点判"现状能力能否直接满足诉求"，定性成三档（复用/配置/要改底层），决定 要不要走
  /design 出方案 。 为什么需要它 ：[[requirement-judgme…
confidence: tentative
source_refs:
- domains/finance/knowledge/gap-judgment.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:gap-judgment.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/gap-judgment.md
  legacy_line: 1
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: gap 判定：现状撑不撑得住诉求（判"要不要设计"的判据） 这篇是干什么的 ：需求处理链 ②判定闸门 的判据。extract 提取出需求点后，对每个点判"现状能力能否直接满足诉求"，定性成三档（复用/配置/要改底层），决定
    要不要走 /design 出方案 。 为什么需要它 ：[[requirement-judgme…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# gap-judgment

## 定义
gap 判定：现状撑不撑得住诉求（判"要不要设计"的判据） 这篇是干什么的 ：需求处理链 ②判定闸门 的判据。extract 提取出需求点后，对每个点判"现状能力能否直接满足诉求"，定性成三档（复用/配置/要改底层），决定 要不要走 /design 出方案 。 为什么需要它 ：[[requirement-judgme…

## 结构
### gap 判定：现状撑不撑得住诉求（判"要不要设计"的判据）

> **这篇是干什么的**：需求处理链 ②判定闸门 的判据。extract 提取出需求点后，对每个点判"现状能力能否直接满足诉求"，定性成三档（复用/配置/要改底层），决定**要不要走 /design 出方案**。
>
> **为什么需要它**：[[requirement-judgment-cases]] 教了"拿底层模型当尺子"，但它明说"底层业务事实沉淀到别处、本文件只引用"——**尺子从哪取、怎么量，没说**。这篇补的就是这个断点：**尺子 = 代码事实，取尺子的地址 = codegraph + code-context，量的动作 = 查全现有能力清单**。
>
> **和 requirement-analysis-spines 的关系**：那篇的 F-数据源空想/F-越界依赖 给了"查存在性"的指针（对照 code-context/cross-calls）；这篇更进一步——不只查"东西在不在"，而是查"**现状能力能否完整满足诉求**"，输出可行动的三档定性。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/gap-judgment.md#文件引言` |
