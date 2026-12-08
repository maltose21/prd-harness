---
schema_version: 1
id: COMMON-RULE-054
type: business-rule
title: 'prd-standard · L0-4: 溯源标注覆盖'
domain: common
tags:
- prd-standard
- 'L0-4: 溯源标注覆盖'
- common
- 'common:prd-standard.md#L0-4: 溯源标注覆盖'
summary: 'L0-4: 溯源标注覆盖'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L0-4: 溯源标注覆盖'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L0-4: 溯源标注覆盖'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 49
  legacy_end_line: 54
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L0-4: 溯源标注覆盖'
  conclusion: 'L0-4: 溯源标注覆盖'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L0-4: 溯源标注覆盖

## 定义
L0-4: 溯源标注覆盖

## 结构
##### L0-4: 溯源标注覆盖
- **规则**：分阶段执行：draft 的每条业务规则、边界条件、异常场景有 `[from:xxx]`/`[来源:xxx]`/`[ref:xxx]`、`⚠️ [代拍决策:产品]` 或唯一 `⚠️ [需确认:产品]`；deliver/final.md 必须移除所有来源/置信度/推测标记、draft 阶段口语化决策标记和产品待确认项
- **验证方式**：draft 逐行扫描 §3 功能需求中的规则行，检查是否有 `[from:`、`[来源:`、`[ref:`、`[代拍决策` 或 `[需确认`；deliver 扫描全文，出现来源标记（含 `[ from ：...]` 这类空格/全角写法）、`置信度`、`置信:`、`⚠️[推断]`、`[推测:...]`、`推断文案/推断展示`、`代拍决策/不对就改/我替你定的`、`[产品]待确认` / `⚠️[待确认:产品]` 即 fail
- **边界条件**：验收标准行可以无溯源（属于产品定义）
- **不满足时**：draft 返回 Writer 补充来源；无来源则按自决闸补 `⚠️ [代拍决策:产品]` + 依据，不能直接甩待确认。deliver 返回裁剪步骤删除标注并把必要未决事项改写成业务语言

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L0-4: 溯源标注覆盖` |
