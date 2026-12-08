---
schema_version: 1
id: FINANCE-RULE-157
type: business-rule
title: marketingbeans · business-rules ·…（6）
domain: finance
tags:
- business-rules
- TRD-批次6-marketingbeans
- finance
- marketingbeans:business-rules#TRD-批次6-marketingbeans
summary: '[TRD-批次6-marketingbeans] - [marketingbeans-R024] AppEnglishJsfServiceImpl.batchTranslate ：app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条且源文案长度不超过50；翻译失败返回空或抛异常，PRD需写降级文案策略(…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次6-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:business-rules#TRD-批次6-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 44
  legacy_end_line: 50
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次6-marketingbeans
  conclusion: '[TRD-批次6-marketingbeans] - [marketingbeans-R024] AppEnglishJsfServiceImpl.batchTranslate ：app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条且源文案长度不超过50；翻译失败返回空或抛异常，PRD需写降级文案策略(…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · business-rules ·…（6）

## 定义
[TRD-批次6-marketingbeans] - [marketingbeans-R024] AppEnglishJsfServiceImpl.batchTranslate ：app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条且源文案长度不超过50；翻译失败返回空或抛异常，PRD需写降级文案策略(…

## 结构
#### [TRD-批次6-marketingbeans]

- [marketingbeans-R024] `AppEnglishJsfServiceImpl.batchTranslate`：app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条且源文案长度不超过50；翻译失败返回空或抛异常，PRD需写降级文案策略(来源:TRD-2025-Q3-1-app英文版上线,代码已验证AppEnglishJsfServiceImpl.batchTranslate,last_verified:2026-09-06)。
- [marketingbeans-R025] `EnglishMatchUtils.test02`：常用豆池文案支持固定匹配和动态正则匹配，动态模板用捕获组替换英文文案；英文版需求不能只配置中文样例，必须给出英文模板和替换个数(来源:TRD-2025-Q3-1-app英文版常用豆池文案,代码已验证EnglishMatchUtils,last_verified:2026-09-06)。
- [marketingbeans-R026] `TableGenerator.main`：英文流水文案表按`int_uservisibleinfo_0001`到`int_uservisibleinfo_0200`分200张表，唯一键为`pin+TransactionCode+language_type`；补写/重放时必须保持同一交易、同一语言幂等(来源:TRD-2025-Q3-1-app英文版其他资料,代码已验证TableGenerator,last_verified:2026-09-06)。
- [marketingbeans-R027] TRD-2025-Q3-1 app英文版要求营销豆work监听binlake动账消息，获取积分流水文案后调用翻译接口并写入语言表；未翻译完成时，查询端不能承诺英文文案同步可见(来源:TRD-2025-Q3-1-app英文版上线,业务描述未代码确认,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次6-marketingbeans` |
