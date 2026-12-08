---
schema_version: 1
id: FINANCE-RULE-149
type: business-rule
title: 手动迁移后门只迁startDbIndex对应单库，放量手册要求先白…
domain: finance
tags:
- 手动迁移后门只迁startDbIndex对应单库
- 放量手册要求先白天验证8号库
- 再夜间交给03:00自动任务全量跑
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
summary: 手动迁移后门只迁startDbIndex对应单库，放量手册要求先白天验证8号库，再夜间交给03:00自动任务全量跑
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
  legacy_id: marketingbeans-R017
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 33
  legacy_end_line: 33
  last_verified_basis: legacy_last_verified
  code_anchor: ToolContronller.marketBeanMigrate
  source: TRD-批次4
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次4-marketingbeans
  conclusion: 手动迁移后门只迁startDbIndex对应单库，放量手册要求先白天验证8号库，再夜间交给03:00自动任务全量跑
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 手动迁移后门只迁startDbIndex对应单库，放量手册要求先白…

## 定义
手动迁移后门只迁startDbIndex对应单库，放量手册要求先白天验证8号库，再夜间交给03:00自动任务全量跑

## 结构
- [marketingbeans-R017] `ToolContronller.marketBeanMigrate`：手动迁移后门只迁startDbIndex对应单库，放量手册要求先白天验证8号库，再夜间交给03:00自动任务全量跑(来源:TRD-2026-H2-20-迁移放量手册,代码已验证ToolContronller.marketBeanMigrate,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次4-marketingbeans` |
