---
schema_version: 1
id: COMMON-RULE-001
type: business-rule
title: action-entry-path-matrix
domain: common
tags:
- action-entry-path-matrix
- 四动作入口矩阵
- 入口完整性单一真相源
- 单一真相源
- 本文件定义
- 一个需求的
- 必须为用户的四个动作
- 各自画清入口
summary: 四动作入口矩阵（建/查/改/撤 入口完整性单一真相源） 单一真相源 。本文件定义"一个需求的 §3A，必须为用户的四个动作(建/查/改/撤)各自画清入口"，每条配 人工核判据 （grep 用来定位到该核的原文，最终判缺靠 Explore
  解引用 + 语义判定，不是"命中即缺"的机械判定——实测证明字面 grep 抓不…
confidence: tentative
source_refs:
- common/knowledge/action-entry-path-matrix.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:action-entry-path-matrix.md
  legacy_type: section
  legacy_path: common/knowledge/action-entry-path-matrix.md
  legacy_line: 1
  legacy_end_line: 18
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 四动作入口矩阵（建/查/改/撤 入口完整性单一真相源） 单一真相源 。本文件定义"一个需求的 §3A，必须为用户的四个动作(建/查/改/撤)各自画清入口"，每条配 人工核判据 （grep 用来定位到该核的原文，最终判缺靠
    Explore 解引用 + 语义判定，不是"命中即缺"的机械判定——实测证明字面 grep 抓不…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# action-entry-path-matrix

## 定义
四动作入口矩阵（建/查/改/撤 入口完整性单一真相源） 单一真相源 。本文件定义"一个需求的 §3A，必须为用户的四个动作(建/查/改/撤)各自画清入口"，每条配 人工核判据 （grep 用来定位到该核的原文，最终判缺靠 Explore 解引用 + 语义判定，不是"命中即缺"的机械判定——实测证明字面 grep 抓不…

## 结构
### 四动作入口矩阵（建/查/改/撤 入口完整性单一真相源）

> **单一真相源**。本文件定义"一个需求的 §3A，必须为用户的四个动作(建/查/改/撤)各自画清入口"，每条配**人工核判据**（grep 用来定位到该核的原文，最终判缺靠 Explore 解引用 + 语义判定，不是"命中即缺"的机械判定——实测证明字面 grep 抓不干净，见 §二）。
>
> **与 7 帧矩阵正交、不替换**：`interaction-path-matrix.md` 管"**创建一个写操作**画全 7 帧没"（入口发起→填写→异常→提交→列表→二次确认→确认后结果）；本表管"**四个用户动作各自的入口**齐没"。7 帧沿一个动作纵向切，本表沿四个动作横向切。两者都是可数结构核对，一篇 §3A 两个都要过。
>
> 被引用（只引用不复制，逐条对照）：
> - `common/skills/sep-completeness-checker/SKILL.md` F1.5（四动作入口核对，半自动人工核，逐条列人工必核结论）
> - `node-contracts/scenario/prototype.yaml` qualityGates（查看结果帧的入口页须与创建帧不同的真实渲染入口页）
>
> **⚠️ 本表是人工核清单，不做 hook 硬闸（实测教训）**：曾拟把判据 B 落成 hook 硬闸(exit 2)，用 7 篇真实 PRD 实测证否——见 §二。核心结论：这个病灶 grep 抓不干净，只能靠 Explore/人工"解引用 + 语义判定"，对齐 [`../../_meta/gate-design-principles.md`](../../_meta/gate-design-principles.md)"设计质量判断禁硬闸"。
>
> **为什么存在**：007→013 系列同一需求跑多版栽同一个坑（7 篇真实 PRD 实测：查看执行结果入口"独立且清楚"只有 2/7=013+009-final，其余 5 篇查看蹭创建/设置弹窗任务列表）。根因一句话：**整套工具链只把「创建」当一等动作，「查看已建结果」被当成创建流程尾巴上的一张静态列表**——于是它默认蹭创建入口、只分到一张列表帧（→无查看路径）、没人管它按不按 SKU（→漏 SKU 列）。7 帧矩阵按"创建的帧"切，里面**根本没有「查看入口」「查看路径」这两个检查项**，AI 每篇凑齐 7 帧、还是每篇缺查看入口。本表按"用户的四个动作"切，把缺口摆成人工必核的检查项。
>
> **为什么这版不做 hook 硬闸（实测教训，别再犯）**（对齐 [`../../_meta/gate-design-principles.md`](../../_meta/gate-design-principles.md)）：曾以为"查看入口独不独立"是客观结构部件、可 grep 硬闸，用 7 篇真实 PRD 实测证否——① **坏样本对字面 grep 隐形**：009-c 写"入口：同任务列表"跨引用、009-cold 干脆不写入口字段，grep 全漏；② **"齿轮"token 反向误伤**：做对了的 013/009-final 都含"齿轮"且出现最多（都在"现状痛点/明说不走齿轮"语境），机械 grep 齿轮会把它们误判成坏样本。好坏的真正差异是"查看长出**独立管理视图** vs 结果**贴回现有列表**"——这是**设计质量判断**，不是词法部件。故本表判据是**人工核清单**（Explore 解引用 + 语义判定），不是 exit-2 硬闸。这与已删的 el-\*/AskUserQuestion 闸同属"查质量判断会被绕"的教训。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/action-entry-path-matrix.md#文件引言` |
