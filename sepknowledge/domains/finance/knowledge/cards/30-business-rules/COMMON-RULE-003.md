---
schema_version: 1
id: COMMON-RULE-003
type: business-rule
title: action-entry-path-matrix · 一、四动作…
domain: common
tags:
- action-entry-path-matrix
- 一、四动作 × 4 判据矩阵
- common
- common:action-entry-path-matrix.md#一、四动作 × 4 判据矩阵
summary: 一、四动作 × 4 判据矩阵
confidence: tentative
source_refs:
- common/knowledge/action-entry-path-matrix.md#一、四动作 × 4 判据矩阵
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:action-entry-path-matrix.md#一、四动作 × 4 判据矩阵
  legacy_type: section
  legacy_path: common/knowledge/action-entry-path-matrix.md
  legacy_line: 30
  legacy_end_line: 44
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一、四动作 × 4 判据矩阵
  conclusion: 一、四动作 × 4 判据矩阵
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# action-entry-path-matrix · 一、四动作…

## 定义
一、四动作 × 4 判据矩阵

## 结构
#### 一、四动作 × 4 判据矩阵

> 一行一条判据，对**每个适用动作**都要核。表格给"查看"动作的示例信号（真实 7 篇里栽最惨的就是查看）；建/改/撤同构套用。**"怎么判"列给的 grep 正则只是"哪里找证据"的线索，不是"命中即判缺"的自动闸**——判缺是 Explore/人工解引用后的语义结论。

| # | 判据 | 治哪个痛点 | 怎么核（找证据的线索 + 语义判） | 缺了谁会知道 |
|---|------|-----------|------------------------------------------|-------------|
| A | **每动作有入口交代**（Entry per action） | 查看入口整个不写 | §3A 是否为每个适用动作交代了入口（不限"入口："冒号格式，叙述式亦可）。找线索 grep：查=`查看\|执行结果\|批次管理\|计划管理\|任务列表`、撤=`撤销\|整批撤销\|删除`。该动作**完全无入口交代** → 报"缺{动作}入口交代"。 | 研发（不知道这动作的入口加哪）；用户（找不到从哪做这动作） |
| B | **查看入口独立性**（View-entry independence）★最核心 | 痛点1 查看蹭创建 + 痛点3 查看入口不独立 | 查看执行结果的入口，**解引用后**是否 == 创建/设置的同一载体。语义信号（非机械 grep）：查看入口写"同任务列表/同上/随列表展示/无独立入口"、或跟到底就是创建那个弹窗 → 报"查看入口未独立"。⚠️**免责**：单条版基线里弹窗看自己那条任务合理，只有**批量跨商品**才判缺；"齿轮"在"现状痛点/明说不走齿轮"处**不算**挂齿轮。 | 研发（照单商品级做，批量/查看无处落）；用户（建完关弹窗无常驻入口回查） |
| C | **查看路径分步**（View-path stepwise） | 痛点4 查看只有一张静态列表、无分步路径 | 在"查看结果/执行结果/批次管理"**段内**看有无从入口到明细的分步路径（线索：段内 `→`/`第N步`；**只看查看段内**，创建路径箭头不算）。仅一张静态列表、无分步 → 报"查看路径不分步"。 | 用户（不知道怎么一步步查到某批次明细/失败原因）；测试（无查看流程可测） |
| D | **查看结果按 SKU**（View-by-SKU） | 痛点2 多商品批量却漏 SKU 维度列 | 触发条件：多商品口径（`多个活动商品\|勾选多个\|批量.*商品\|商品\s*[×xX]\s*天`；单商品需求豁免）。触发后看**查看结果表/列表表头**有无 `活动商品\|商品名称\|商品编号\|SKU`。无 → 报"查看结果未按 SKU 拆分"。 | 用户（批量建了 N 个商品，查看只有汇总、看不到哪个成/败）；运营（无法按商品核对） |

> **判定性质**：本表判据是**半自动人工核**——grep 正则用来"定位到该核的原文"，最终判缺靠 Explore 解引用 + 语义判定，产出"人工必核结论"交 reviewer/PM，不冒充"命中即不合格"的自动闸（实测证明字面 grep 抓不干净，见 §二）。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/action-entry-path-matrix.md#一、四动作 × 4 判据矩阵` |
