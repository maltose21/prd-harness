---
schema_version: 1
id: FINANCE-RULE-159
type: business-rule
title: 常用豆池文案支持固定匹配和动态正则匹配，动态模板用捕获组替换英文文案
domain: finance
tags:
- 常用豆池文案支持固定匹配和动态正则匹配
- 动态模板用捕获组替换英文文案
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 常用豆池文案支持固定匹配和动态正则匹配，动态模板用捕获组替换英文文案；英文版需求不能只配置中文样例，必须给出英文模板和替换个数
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次6-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R025
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 47
  legacy_end_line: 47
  last_verified_basis: legacy_last_verified
  code_anchor: EnglishMatchUtils.test02
  source: TRD-批次6
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次6-marketingbeans
  conclusion: 常用豆池文案支持固定匹配和动态正则匹配，动态模板用捕获组替换英文文案；英文版需求不能只配置中文样例，必须给出英文模板和替换个数
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 常用豆池文案支持固定匹配和动态正则匹配，动态模板用捕获组替换英文文案

## 定义
常用豆池文案支持固定匹配和动态正则匹配，动态模板用捕获组替换英文文案；英文版需求不能只配置中文样例，必须给出英文模板和替换个数

## 结构
- [marketingbeans-R025] `EnglishMatchUtils.test02`：常用豆池文案支持固定匹配和动态正则匹配，动态模板用捕获组替换英文文案；英文版需求不能只配置中文样例，必须给出英文模板和替换个数(来源:TRD-2025-Q3-1-app英文版常用豆池文案,代码已验证EnglishMatchUtils,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次6-marketingbeans` |
