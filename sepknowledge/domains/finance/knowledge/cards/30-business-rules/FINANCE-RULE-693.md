---
schema_version: 1
id: FINANCE-RULE-693
type: business-rule
title: thinking-model-grading · AUTH 鉴权迁…
domain: finance
tags:
- thinking-model-grading
- AUTH 鉴权迁移（运营后台采销工作台，
- finance
- finance:thinking-model-grading.md#AUTH 鉴权迁移（运营后台采销工作台，迁移分工overlay）
summary: AUTH 鉴权迁移（运营后台采销工作台，迁移分工overlay）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#AUTH 鉴权迁移（运营后台采销工作台，迁移分工overlay）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#AUTH 鉴权迁移（运营后台采销工作台，迁移分工overlay）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 186
  legacy_end_line: 192
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: AUTH 鉴权迁移（运营后台采销工作台，迁移分工overlay）
  conclusion: AUTH 鉴权迁移（运营后台采销工作台，迁移分工overlay）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · AUTH 鉴权迁…

## 定义
AUTH 鉴权迁移（运营后台采销工作台，迁移分工overlay）

## 结构
#### AUTH 鉴权迁移（运营后台采销工作台，迁移分工overlay）
- □ 授权主体迁移明确（谁签发权限、老京麦是否过渡保留）
- □ 自营/供应商双身份识别（判定参数、缺参兜底）
- □ 跳转鉴权时序（先查权限再放行）+ 查不到补登录兜底
- □ 降级开关 + 灰度方式 + 全量时间点
达标：3/4=✅ | 2/4=⚠️ | ≤1/4=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#AUTH 鉴权迁移（运营后台采销工作台，迁移分工overlay）` |
