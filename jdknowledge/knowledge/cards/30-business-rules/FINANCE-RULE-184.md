---
schema_version: 1
id: FINANCE-RULE-184
type: business-rule
title: marketingbeans · data-model · TRD…（4）
domain: finance
tags:
- data-model
- TRD-批次6-marketingbeans
- finance
- marketingbeans:data-model#TRD-批次6-marketingbeans
summary: '[TRD-批次6-marketingbeans] - int uservisibleinfo 0001 至 int uservisibleinfo 0200 ：app英文版新增语言表分片，用于保存 pin 、 TransactionCode
  、 user visible info 、 language type 和创…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/data-model.md#TRD-批次6-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:data-model#TRD-批次6-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/data-model.md
  legacy_line: 39
  legacy_end_line: 43
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次6-marketingbeans
  conclusion: '[TRD-批次6-marketingbeans] - int uservisibleinfo 0001 至 int uservisibleinfo 0200 ：app英文版新增语言表分片，用于保存 pin 、 TransactionCode
    、 user visible info 、 language type 和创…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · data-model · TRD…（4）

## 定义
[TRD-批次6-marketingbeans] - int uservisibleinfo 0001 至 int uservisibleinfo 0200 ：app英文版新增语言表分片，用于保存 pin 、 TransactionCode 、 user visible info 、 language type 和创…

## 结构
#### [TRD-批次6-marketingbeans]

- `int_uservisibleinfo_0001`至`int_uservisibleinfo_0200`：app英文版新增语言表分片，用于保存`pin`、`TransactionCode`、`user_visible_info`、`language_type`和创建/更新时间，唯一键为`pin+TransactionCode+language_type`(来源:TRD-2025-Q3-1-app英文版其他资料,代码已验证TableGenerator)。
- `englishTemplate`：常用豆池文案以DUCC JSON配置承载固定文案、动态正则、英文模板和替换位数量，DB查询可通过常用豆池配置减少(来源:TRD-2025-Q3-1-app英文版操作流程,代码已验证EnglishMatchUtils)。
- TRD-2025-Q3-1常用豆池文案表列出豆池、流水条数、中文文案样例、英文文案和正则；需求调整文案时要同时维护中文样例与英文输出，不能只改查询接口(来源:TRD-2025-Q3-1-常用豆池文案,业务描述未代码确认)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/data-model.md#TRD-批次6-marketingbeans` |
