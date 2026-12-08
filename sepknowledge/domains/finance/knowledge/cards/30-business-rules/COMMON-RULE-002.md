---
schema_version: 1
id: COMMON-RULE-002
type: business-rule
title: action-entry-path-matrix · 零、怎么用（…
domain: common
tags:
- action-entry-path-matrix
- 零、怎么用（30 秒）
- common
- common:action-entry-path-matrix.md#零、怎么用（30 秒）
summary: 零、怎么用（30 秒）
confidence: tentative
source_refs:
- common/knowledge/action-entry-path-matrix.md#零、怎么用（30 秒）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:action-entry-path-matrix.md#零、怎么用（30 秒）
  legacy_type: section
  legacy_path: common/knowledge/action-entry-path-matrix.md
  legacy_line: 19
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 零、怎么用（30 秒）
  conclusion: 零、怎么用（30 秒）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# action-entry-path-matrix · 零、怎么用（…

## 定义
零、怎么用（30 秒）

## 结构
#### 零、怎么用（30 秒）

1. **先声明适用动作**：对本需求，判「建/查/改/撤」四动作里哪几个适用。判据="用户会不会做这个动作"——纯展示需求只有"查"（豁免建/改/撤）；单纯新建无撤销的豁免"撤"。§3A 开头一句列出适用动作，不适用的显式标"本需求无 X 动作"。
2. **对每个适用动作核判据 A-D**，产出**人工必核结论**（不是"缺即不合格"的机械判定）。手段：
   - **Explore 读原文 + 解引用**：查看入口写"同上/同任务列表"要**跟到它引的那个载体**再判，不能只看字面。
   - **语义判定**：判据 B（查看入口独不独立）看的是"查看是否长出独立管理视图 vs 贴回创建那个弹窗列表"，是设计判断，不是数 token。
3. **每条判据产出"存疑/需核"项**，报"{动作} 的 {判据X} 存疑 + 原文位置"，交 reviewer/PM 判——**不替人拍通过/不通过**。
4. **最核心、单独加强**（见 §二）：判据 B「查看入口独立性」——同时治痛点 1（查看蹭创建）+ 痛点 3（查看入口不独立），是真实 7 篇里最高频错法（5/7 中招）。⚠️ 但**别机械 grep"齿轮"**：做对的 013/009-final 也含"齿轮"（在"现状痛点/明说不走齿轮"处），机械 grep 会误杀。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/action-entry-path-matrix.md#零、怎么用（30 秒）` |
