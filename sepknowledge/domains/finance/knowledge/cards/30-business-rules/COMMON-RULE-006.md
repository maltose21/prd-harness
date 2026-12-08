---
schema_version: 1
id: COMMON-RULE-006
type: business-rule
title: action-entry-path-matrix · ★ "挂齿轮…
domain: common
tags:
- action-entry-path-matrix
- ★ "挂齿轮"别机械 grep——齿轮几
- common
- common:action-entry-path-matrix.md#★ "挂齿轮"别机械 grep——齿轮几乎只出现在"现状痛点"，会误杀好样本
summary: ★ "挂齿轮"别机械 grep——齿轮几乎只出现在"现状痛点"，会误杀好样本
confidence: tentative
source_refs:
- common/knowledge/action-entry-path-matrix.md#★ "挂齿轮"别机械 grep——齿轮几乎只出现在"现状痛点"，会误杀好样本
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:action-entry-path-matrix.md#★ "挂齿轮"别机械 grep——齿轮几乎只出现在"现状痛点"，会误杀好样本
  legacy_type: section
  legacy_path: common/knowledge/action-entry-path-matrix.md
  legacy_line: 56
  legacy_end_line: 64
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: ★ "挂齿轮"别机械 grep——齿轮几乎只出现在"现状痛点"，会误杀好样本
  conclusion: ★ "挂齿轮"别机械 grep——齿轮几乎只出现在"现状痛点"，会误杀好样本
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# action-entry-path-matrix · ★ "挂齿轮…

## 定义
★ "挂齿轮"别机械 grep——齿轮几乎只出现在"现状痛点"，会误杀好样本

## 结构
##### ★ "挂齿轮"别机械 grep——齿轮几乎只出现在"现状痛点"，会误杀好样本

- **病灶（真实语境）**：批量/查看能力被写成"在**某个商品行**的**操作齿轮**里点"。齿轮是单商品行级入口，承载不了跨多商品的批量/全局查看。
- **⚠️ 实测反例（为什么不能 grep 齿轮判缺）**：做对的 **013 含"齿轮"×5（全场最多）、009-final 也含"齿轮"**——但它们的齿轮全在"现状齿轮是单条入口，**不复用**行内齿轮""**不走**单商品齿轮"这类**描述现状痛点 / 明说不挂齿轮**的语境。机械 grep"齿轮"会把这两个正确样本误判成坏样本。7 篇里**没有一句**说"新方案挂齿轮"。
- **怎么核（人工）**：看的是"**新方案的**批量/查看入口是否落在单商品齿轮"，要区分"描述现状痛点里的齿轮"（不算）和"新方案真挂齿轮"（才算）。这是语义判断，grep 做不到。
- **对齐**：`requirement-analysis-spines.md` 的「F-入口形态错配（单条→批量别把批量塞进单对象行内齿轮，应升页面级入口）」——本判据是它的人工核落地，不是一条 grep。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/action-entry-path-matrix.md#★ "挂齿轮"别机械 grep——齿轮几乎只出现在"现状痛点"，会误杀好样本` |
