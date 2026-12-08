---
schema_version: 1
id: COMMON-RULE-005
type: business-rule
title: action-entry-path-matrix · ★ "查看蹭…
domain: common
tags:
- action-entry-path-matrix
- ★ "查看蹭创建/设置弹窗"怎么判——要
- common
- common:action-entry-path-matrix.md#★ "查看蹭创建/设置弹窗"怎么判——要解引用，不能只看字面
summary: ★ "查看蹭创建/设置弹窗"怎么判——要解引用，不能只看字面
confidence: tentative
source_refs:
- common/knowledge/action-entry-path-matrix.md#★ "查看蹭创建/设置弹窗"怎么判——要解引用，不能只看字面
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:action-entry-path-matrix.md#★ "查看蹭创建/设置弹窗"怎么判——要解引用，不能只看字面
  legacy_type: section
  legacy_path: common/knowledge/action-entry-path-matrix.md
  legacy_line: 49
  legacy_end_line: 55
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: ★ "查看蹭创建/设置弹窗"怎么判——要解引用，不能只看字面
  conclusion: ★ "查看蹭创建/设置弹窗"怎么判——要解引用，不能只看字面
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# action-entry-path-matrix · ★ "查看蹭…

## 定义
★ "查看蹭创建/设置弹窗"怎么判——要解引用，不能只看字面

## 结构
##### ★ "查看蹭创建/设置弹窗"怎么判——要解引用，不能只看字面

- **病灶**：§3A 写"批量创建：在**设置库存任务弹窗**新建"，又写"查看执行结果：在**设置库存任务弹窗**看任务列表"——两动作挂同一弹窗。看似都有入口，实则查看没独立入口，用户建完关掉弹窗后**再想查执行结果无处可进**（那弹窗是创建流程的一部分，不是常驻查看入口）。
- **怎么核（人工，非机械 grep）**：抽查看入口的挂载点，**跟到底**（写"同上/同任务列表"要解引用到它指的载体），判它是否就是创建/设置那个弹窗。是 → 判缺。
- **为什么不能字面 grep**（实测）：真实坏样本里 009-c 写"入口：同任务列表"（跨引用）、009-cold **不写入口字段**，字面 grep"设置库存任务弹窗"全漏；创建入口串和查看入口串在 7 篇里**从来不是同一字符串**（各写各的），"串相等"永不命中=死闸。故只能解引用后语义判。
- **为什么"查看蹭创建弹窗"判缺**：查看是独立动作，需一个**离开创建流程后仍能进**的入口（常驻列表页/独立菜单/批次管理 tab）。挂创建弹窗里 = 只在"正在创建"时能看，不满足独立性。013 用页面级「计划管理」、009-final 用常亮「批量任务管理」正是修掉这点。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/action-entry-path-matrix.md#★ "查看蹭创建/设置弹窗"怎么判——要解引用，不能只看字面` |
