---
schema_version: 1
id: COMMON-RULE-053
type: business-rule
title: 'prd-standard · L0-2: 功能点子字段完整（按需求…'
domain: common
tags:
- prd-standard
- 'L0-2: 功能点子字段完整（按需求类型'
- common
- 'common:prd-standard.md#L0-2: 功能点子字段完整（按需求类型）'
summary: 'L0-2: 功能点子字段完整（按需求类型）'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L0-2: 功能点子字段完整（按需求类型）'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L0-2: 功能点子字段完整（按需求类型）'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 32
  legacy_end_line: 42
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L0-2: 功能点子字段完整（按需求类型）'
  conclusion: 'L0-2: 功能点子字段完整（按需求类型）'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L0-2: 功能点子字段完整（按需求…

## 定义
L0-2: 功能点子字段完整（按需求类型）

## 结构
##### L0-2: 功能点子字段完整（按需求类型）
- **规则**：每个功能点先标注需求类型（决策/状态流转/消费写/展示聚合），再包含对应子字段：
  - **通用必备**（所有类型）：场景描述、业务规则、验收标准、架构定位、入参出参
  - **决策类**额外：边界条件（不执行条件穷举）/ 异常场景
  - **状态流转类**额外：**状态流转表**（状态枚举+合法转移+终态）/ 回滚补偿 / 异常场景
  - **消费写类**额外：**幂等+扣减顺序说明** / 回滚补偿 / 异常场景
  - **展示聚合类**额外：**字段来源表** / 降级展示（空态+部分失败）
- **验证方式**：先检测类型标注，再按类型检测对应子字段标题存在
- **边界条件**：边界/异常/状态表没有外部来源时，先按自决闸给默认方案；标 `⚠️ [代拍决策:产品]` + 依据 + "不对就改" 算通过。只有全流程唯一产品问题才可标 `⚠️ [需确认:产品]`
- **不满足时**：返回 Writer 补全。**关键**：状态流转类缺状态流转表、消费写类缺幂等说明、展示类缺降级，即使"业务规则"字段非空也判 fail（防止用决策类形态套非决策类需求）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L0-2: 功能点子字段完整（按需求类型）` |
