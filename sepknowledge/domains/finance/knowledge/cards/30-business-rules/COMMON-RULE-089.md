---
schema_version: 1
id: COMMON-RULE-089
type: business-rule
title: source-annotation-standard · 规则
domain: common
tags:
- source-annotation-standard
- 规则
- common
- common:source-annotation-standard.md#规则
summary: 规则
confidence: tentative
source_refs:
- common/knowledge/source-annotation-standard.md#规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:source-annotation-standard.md#规则
  legacy_type: section
  legacy_path: common/knowledge/source-annotation-standard.md
  legacy_line: 36
  legacy_end_line: 45
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 规则
  conclusion: 规则
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# source-annotation-standard · 规则

## 定义
规则

## 结构
#### 规则

- 没有明确来源 → 先查代码/知识库/历史决策；仍无来源但能自决的，标 `⚠️ [代拍决策:产品]` 并写依据；真不可自决且保留为全流程唯一产品问题的，才标 `⚠️ [需确认:产品]`
- 不编造来源
- 竞品和会议用 `[ref:]` 前缀，区别于 `[from:]`
- 代码来源需标明仓库（jd-sep 或 fin-point-mall）
- **新鲜度约束**：来源命中 knowledge-loader「新鲜度告警」或 `_meta/kb-status.md` 状态列的 `TTL到期/过期/stale/expired/需 /sync-core/需 /ground-check/可能过期` 时，只能作为待复核线索；强事实词（现状/已支持/复用现有/已确认）必须补 `origin/release`、codegraph 或真实前端证据后才可写成确认，否则标 `⚠️ [过期知识待复核]` 或转待产研讨论。
- **/design 方案设计的三态强制分离**：`[from:...代码 file:line]`=实锤 / `[推测:...]`=推测 / `⚠️[需确认:研发]`=盲区。把推测写成实锤是比漏写更重的错。file:line 级引用只进 design 的 reasoning 文件，不进 PRD 正文（正文仓库级即可）。
- **现状/已确认声明闸**：draft 正文写“现状/已支持/复用现有/沿用当前/已确认”等强事实词时，来源必须证明同一动作、同一时机、同一对象、同一分支方向；否则只能写“现状只证明 X，本需求新增/待研发确认 Y”。创建时校验≠执行时兜底，展示复用字段≠现状已回写字段，普通路径≠分片/青绿/父子/伊藤路径，白名单放行≠黑名单拦截。
- **/harvest 证据链恢复**：知识回采以 `deliver/final.md` 的最终口径为候选结论，以 `draft/design/extract/review` 过程文件或 PM 确认为来源证据。只有 final.md 而没有过程证据时，只能列候选，不得写库。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/source-annotation-standard.md#规则` |
