---
schema_version: 1
id: COMMON-RULE-088
type: business-rule
title: source-annotation-standard · 来源标注
domain: common
tags:
- source-annotation-standard
- 来源标注
- common
- common:source-annotation-standard.md#来源标注
summary: 来源标注
confidence: tentative
source_refs:
- common/knowledge/source-annotation-standard.md#来源标注
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:source-annotation-standard.md#来源标注
  legacy_type: section
  legacy_path: common/knowledge/source-annotation-standard.md
  legacy_line: 15
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 来源标注
  conclusion: 来源标注
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# source-annotation-standard · 来源标注

## 定义
来源标注

## 结构
#### 来源标注

| 标注 | 含义 |
|------|------|
| `[from:原始文档]` | 直接来自输入材料 |
| `[from:PM确认]` | 来自 PM 追问回答 |
| `[from:Constitution#N]` | 来自业务宪法第 N 条 |
| `[from:learned-rule-NNN]` | 来自已学习规则 |
| `[from:codegraph]` | codegraph 代码分析验证 |
| `[from:jd-sep代码]` | 来自 jd-sep 仓库代码分析 |
| `[from:fin-point-mall代码]` | 来自 fin-point-mall 仓库代码分析 |
| `[from:<repo>代码 Xxx.java:NN]` | **file:line 级精度**（仅用于 /design 的 reasoning 文件，PRD 正文不用） |
| `[推测:基于X,未验证]` | 方案设计里未经代码验证的推断（/design 专用，必须与实锤区分） |
| `[from:客服QA]` | 来自客服 QA 数据 |
| `[from:历史PRD]` | 来自历史 PRD |
| `[ref:竞品-{name}]` | 竞品参考 |
| `[ref:会议 YYYY-MM-DD]` | 会议纪要参考 |
| `⚠️ [代拍决策:产品]` | 无外部来源，但已按自决闸给出默认决策（必须附依据 + "不对就改"） |
| `⚠️ [需确认:产品]` | 无法自决、且进入全流程唯一产品问题的待确认项 |
| `⚠️ [需确认:研发]` | 代码查不到、待研发确认（/design 盲区标注） |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/source-annotation-standard.md#来源标注` |
