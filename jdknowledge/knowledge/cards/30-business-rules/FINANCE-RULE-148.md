---
schema_version: 1
id: FINANCE-RULE-148
type: business-rule
title: 并发扣减余额不匹配时SQL使用非法哨兵值触发Vitess回滚，这是…
domain: finance
tags:
- 并发扣减余额不匹配时SQL使用非法哨兵值触发Vitess回滚
- 这是防并发设计而非脏数据
- 排障PRD需避免误清洗该哨兵
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 并发扣减余额不匹配时SQL使用非法哨兵值触发Vitess回滚，这是防并发设计而非脏数据，排障PRD需避免误清洗该哨兵
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次4-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R016
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 32
  legacy_end_line: 32
  last_verified_basis: legacy_last_verified
  code_anchor: MarketingBeanMapper.updateBatchMarketingBean
  source: TRD-批次4
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次4-marketingbeans
  conclusion: 并发扣减余额不匹配时SQL使用非法哨兵值触发Vitess回滚，这是防并发设计而非脏数据，排障PRD需避免误清洗该哨兵
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 并发扣减余额不匹配时SQL使用非法哨兵值触发Vitess回滚，这是…

## 定义
并发扣减余额不匹配时SQL使用非法哨兵值触发Vitess回滚，这是防并发设计而非脏数据，排障PRD需避免误清洗该哨兵

## 结构
- [marketingbeans-R016] `MarketingBeanMapper.updateBatchMarketingBean`：并发扣减余额不匹配时SQL使用非法哨兵值触发Vitess回滚，这是防并发设计而非脏数据，排障PRD需避免误清洗该哨兵(来源:TRD-2025-Q4-单库扣除异常,代码已验证MarketingBeanMapper.updateBatchMarketingBean,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次4-marketingbeans` |
