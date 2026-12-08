---
schema_version: 1
id: COMMON-RULE-034
type: business-rule
title: prd-process-rules · PRD 阶段不写入知识库
domain: common
tags:
- prd-process-rules
- PRD 阶段不写入知识库
- common
- common:prd-process-rules.md#PRD 阶段不写入知识库
summary: PRD 阶段不写入知识库
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#PRD 阶段不写入知识库
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#PRD 阶段不写入知识库
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 45
  legacy_end_line: 53
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: PRD 阶段不写入知识库
  conclusion: PRD 阶段不写入知识库
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · PRD 阶段不写入知识库

## 定义
PRD 阶段不写入知识库

## 结构
##### PRD 阶段不写入知识库

/extract、/design、/draft、/prototype、/deliver 都属于 PRD 流程产物阶段（BRD→评审→修改→终版），评审过程可能反复修改。此阶段：
- 只负责输出文档、发现需求点和问题点
- 不触发知识沉淀提议
- 不建议运行 /learn

终版 PRD 确认后，使用 /harvest 进行知识采集和沉淀。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#PRD 阶段不写入知识库` |
