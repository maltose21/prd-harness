---
schema_version: 1
id: FINANCE-RULE-158
type: business-rule
title: app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条…
domain: finance
tags:
- app英文版流水文案翻译调用多语言RPC
- 单次源文案不宜超过10条且源文案长度不超过50
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条且源文案长度不超过50；翻译失败返回空或抛异常，PRD需写降级文案策略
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
  legacy_id: marketingbeans-R024
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 46
  legacy_end_line: 46
  last_verified_basis: legacy_last_verified
  code_anchor: AppEnglishJsfServiceImpl.batchTranslate
  source: TRD-批次6
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次6-marketingbeans
  conclusion: app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条且源文案长度不超过50；翻译失败返回空或抛异常，PRD需写降级文案策略
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条…

## 定义
app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条且源文案长度不超过50；翻译失败返回空或抛异常，PRD需写降级文案策略

## 结构
- [marketingbeans-R024] `AppEnglishJsfServiceImpl.batchTranslate`：app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条且源文案长度不超过50；翻译失败返回空或抛异常，PRD需写降级文案策略(来源:TRD-2025-Q3-1-app英文版上线,代码已验证AppEnglishJsfServiceImpl.batchTranslate,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次6-marketingbeans` |
