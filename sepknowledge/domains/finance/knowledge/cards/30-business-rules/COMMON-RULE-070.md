---
schema_version: 1
id: COMMON-RULE-070
type: business-rule
title: prd-standard · 质量层级判定流程（Reviewer…
domain: common
tags:
- prd-standard
- 质量层级判定流程（Reviewer 使用
- common
- common:prd-standard.md#质量层级判定流程（Reviewer 使用）
summary: 质量层级判定流程（Reviewer 使用）
confidence: tentative
source_refs:
- common/knowledge/prd-standard.md#质量层级判定流程（Reviewer 使用）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-standard.md#质量层级判定流程（Reviewer 使用）
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 181
  legacy_end_line: 198
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 质量层级判定流程（Reviewer 使用）
  conclusion: 质量层级判定流程（Reviewer 使用）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · 质量层级判定流程（Reviewer…

## 定义
质量层级判定流程（Reviewer 使用）

## 结构
#### 质量层级判定流程（Reviewer 使用）

```
1. 检查 L0-1 ~ L0-5 → 任一 fail → 返回 Writer，不检查 L1
2. L0 全通过 → 检查 L1-1 ~ L1-9（L1-9冗余为非阻塞提醒）
   - 非阻塞项 fail → 执行降级
   - 降级后仍 fail → 标记 "L1 未通过"
   - L1-4(宪法合规) fail → 不可降级，返回 Writer
   - L1-7(涉交互字段级规格) fail → 不可降级，返回 Writer；纯后端 n/a
   - L1-8 中“正文/配图/验收自相矛盾” fail → 不可降级，返回 Writer
3. L1 全通过（含降级后通过）→ 检查 L2-1 ~ L2-4
   - fail → 执行降级
   - 标记 "达到 L1，L2 缺口: [列表]"
4. 输出判定：L2/L1/L0/L0-未通过
```

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#质量层级判定流程（Reviewer 使用）` |
