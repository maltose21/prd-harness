---
schema_version: 1
id: COMMON-RULE-064
type: business-rule
title: 'prd-standard · L1-9: 无冗余表述（同一事实只讲…'
domain: common
tags:
- prd-standard
- 'L1-9: 无冗余表述（同一事实只讲一次'
- common
- 'common:prd-standard.md#L1-9: 无冗余表述（同一事实只讲一次）'
summary: 'L1-9: 无冗余表述（同一事实只讲一次）'
confidence: tentative
source_refs:
- 'common/knowledge/prd-standard.md#L1-9: 无冗余表述（同一事实只讲一次）'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:prd-standard.md#L1-9: 无冗余表述（同一事实只讲一次）'
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 127
  legacy_end_line: 139
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'L1-9: 无冗余表述（同一事实只讲一次）'
  conclusion: 'L1-9: 无冗余表述（同一事实只讲一次）'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · L1-9: 无冗余表述（同一事实只讲…

## 定义
L1-9: 无冗余表述（同一事实只讲一次）

## 结构
##### L1-9: 无冗余表述（同一事实只讲一次）
- **判据尺子**：站在**读 PRD 的人**的视角——"这句话，前面是不是已经用差不多的话说过了？"同一个事实/规则/场景在多个章节被重复陈述，除去重复不损失信息=冗余。这是 L1-8（信息够不够）的对偶：L1-8 管"缺不缺"，L1-9 管"重不重"。对齐全局「说人话」硬规则（每句话要有信息增量）。
- **常见冗余源（积分商城 PRD 实测）**：
  1. **同一功能点的"用户场景"与"功能简述"重复**——两块都在讲"从哪进入→操作什么→结果"。合并为一段，不写两遍。
  2. **§1 背景 / §2 用户故事 / §3 功能简述 / §4 验收标准 反复复述同一操作**——一个"下拉加选项"被说四五遍。背景只讲"为什么做"，功能只讲"做什么"，验收只讲"怎么算做对"，各司其职不互相抄。
  3. **§3 业务规则与 §3A 控件表重复写字段规格**——§3A 是把 §3 规格**投影**到控件（指明哪个控件承载），不是重抄一遍取值范围。
  4. **同一约束在规则、边界、异常里各写一次**——只在最相关的一处写。
- **验证方式**：Reviewer 通读，标出"删掉不损失信息"的重复段；completeness-checker 可核 §3 场景/简述是否两块讲同一事。
- **边界条件**：**结构性必要的呼应不算冗余**——验收标准本就要复述功能点的可验证形态、§3A 投影本就要点名 §3 规格由哪个控件承载。判据是"除去后是否损失信息/可核对性"，不是"字面出现两次就删"。安全/资损相关的强调性重复（如硬约束）保留。
- **不满足时降级**：Writer 合并重复段，保留信息量最大的一处，其余删或改为一句引用（"见 §3.1"）。冗余不阻塞交付（是可读性问题非正确性问题），但 L1 记一条提醒。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#L1-9: 无冗余表述（同一事实只讲一次）` |
