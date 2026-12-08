---
schema_version: 1
id: FINANCE-RULE-508
type: business-rule
title: factor-index
domain: finance
tags:
- factor-index
- 思维因子全局索引
- 单表速查
- 框架因子族的唯一索引
- 判完需求类型后
- 必扫
- 高频
- 列定位该扫哪些
summary: 思维因子全局索引（单表速查） 框架因子族的唯一索引。判完需求类型后，按"必扫/高频"列定位该扫哪些，不必通读全文。 详细追问形式/理想示例： 通用因子 见 common/knowledge/thinking-factors-generic.md
  ， 域因子 见 domains/finance/knowledge/th…
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 1
  legacy_end_line: 7
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 思维因子全局索引（单表速查） 框架因子族的唯一索引。判完需求类型后，按"必扫/高频"列定位该扫哪些，不必通读全文。 详细追问形式/理想示例： 通用因子 见 common/knowledge/thinking-factors-generic.md
    ， 域因子 见 domains/finance/knowledge/th…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index

## 定义
思维因子全局索引（单表速查） 框架因子族的唯一索引。判完需求类型后，按"必扫/高频"列定位该扫哪些，不必通读全文。 详细追问形式/理想示例： 通用因子 见 common/knowledge/thinking-factors-generic.md ， 域因子 见 domains/finance/knowledge/th…

## 结构
### 思维因子全局索引（单表速查）

> 框架因子族的唯一索引。判完需求类型后，按"必扫/高频"列定位该扫哪些，不必通读全文。
> 详细追问形式/理想示例：**通用因子**见 `common/knowledge/thinking-factors-generic.md`，**域因子**见 `domains/finance/knowledge/thinking-factors.md` 对应族；类型→骨架见 `requirement-type-spines.md`。
> **频率分层**：🔴实证高频(33篇样本反复出现,必扫) / 🟡按概念触发(出现对应概念才扫) / 🟢防盲区储备(语料无实证,命中才展开,默认折叠)。
> **定义位置**列：`通用`=定义在 `common/knowledge/thinking-factors-generic.md`；`域`=定义在 `domains/finance/knowledge/thinking-factors.md`；`框架`=M模式/元特征，定义在 `common/knowledge/thinking-patterns-framework.md`；`通用+域`=该行跨两文件（如 MS1-6 通用 / MS7-8 域）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#文件引言` |
