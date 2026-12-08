---
schema_version: 1
id: COMMON-RULE-024
type: business-rule
title: interaction-path-matrix · ★ 第 1 帧…
domain: common
tags:
- interaction-path-matrix
- ★ 第 1 帧「入口发起帧」——发起按钮
- common
- common:interaction-path-matrix.md#★ 第 1 帧「入口发起帧」——发起按钮必须锚在真实渲染帧
summary: ★ 第 1 帧「入口发起帧」——发起按钮必须锚在真实渲染帧
confidence: tentative
source_refs:
- common/knowledge/interaction-path-matrix.md#★ 第 1 帧「入口发起帧」——发起按钮必须锚在真实渲染帧
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:interaction-path-matrix.md#★ 第 1 帧「入口发起帧」——发起按钮必须锚在真实渲染帧
  legacy_type: section
  legacy_path: common/knowledge/interaction-path-matrix.md
  legacy_line: 49
  legacy_end_line: 57
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: ★ 第 1 帧「入口发起帧」——发起按钮必须锚在真实渲染帧
  conclusion: ★ 第 1 帧「入口发起帧」——发起按钮必须锚在真实渲染帧
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# interaction-path-matrix · ★ 第 1 帧…

## 定义
★ 第 1 帧「入口发起帧」——发起按钮必须锚在真实渲染帧

## 结构
##### ★ 第 1 帧「入口发起帧」——发起按钮必须锚在真实渲染帧

- **病灶**：原型把"批量新增/批量设置"按钮画在**手写的改造后弹窗**里（那是设想的目标态），而**真实渲染的入口页/现状弹窗上并没有这个按钮**（线上还不存在该能力）。于是 §3A 看似有入口，实则没回答"这个新按钮要加到哪个真实页面的哪个真实位置"。
- **可数判据（三步，任一不过即缺）**：
  1. **数真实渲染入口帧**：§3A 现状/基线小节引用的 png 里，至少 1 张 caption 标注为"入口页/现状入口/列表页/基线页/真实渲染"。张数 = 0 → 缺（对齐 completeness F1.4a）。
  2. **发起按钮落点接地**：发起本流程的按钮（「批量新增\|批量设置\|新增任务」等）出现的那一帧，是否为真实渲染帧或 1:1 复刻现状帧。若发起按钮**仅出现在手写/示意帧**（html/caption 声明"非真实渲染/高保真示意/手写原型"）、真实渲染帧里 grep 不到该按钮 → **缺**。判据：在真实渲染帧的 html/caption 内 grep 发起按钮 token，命中 0 = 缺。
  3. **与贯通线交叉**：入口页 caption 与 `capability-graph.yaml` 该能力 `flow.进入` + `frontends.shop.ref` 指向页面一致（如"活动商品管理页 /activityShopManage"）。不一致 → 报"入口图页面与贯通线不符"（对齐 completeness F1.4b）。
- **为什么"发起按钮在手写弹窗里"仍判缺**：原型的价值是告诉研发"改哪个真实页面"。发起按钮只在手写目标态出现 = 只画了"改完长啥样"，没画"从哪个真实页面的哪个位置改起"——研发照着做会挂错页。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/interaction-path-matrix.md#★ 第 1 帧「入口发起帧」——发起按钮必须锚在真实渲染帧` |
