---
schema_version: 1
id: SEP-RULE-045
type: business-rule
title: 追加任务批量撤销仅撤未执行任务，撤0条返回计数不报错
domain: sep
tags:
- 追加任务批量撤销仅撤未执行任务
- 撤0条返回计数不报错
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 定时追加库存任务支持按任务id批量撤销，仅未执行（Processing）的任务可撤、已执行（Success/Fail）保留不可撤，撤销为软删；批量撤销撤0条时不再报错而是返回撤销/跳过计数，PRD需写明返回计数口径而非报错
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R028
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 47
  legacy_end_line: 47
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareInventoryJobBatchCancelHandler.doProcess
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 定时追加库存任务支持按任务id批量撤销，仅未执行（Processing）的任务可撤、已执行（Success/Fail）保留不可撤，撤销为软删；批量撤销撤0条时不再报错而是返回撤销/跳过计数，PRD需写明返回计数口径而非报错
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 追加任务批量撤销仅撤未执行任务，撤0条返回计数不报错

## 定义
定时追加库存任务支持按任务id批量撤销，仅未执行（Processing）的任务可撤、已执行（Success/Fail）保留不可撤，撤销为软删；批量撤销撤0条时不再报错而是返回撤销/跳过计数，PRD需写明返回计数口径而非报错

## 结构
- [jd-sep-R028] `ActivityWareInventoryJobBatchCancelHandler.doProcess`：定时追加库存任务支持按任务id批量撤销，仅未执行（Processing）的任务可撤、已执行（Success/Fail）保留不可撤，撤销为软删；批量撤销撤0条时不再报错而是返回撤销/跳过计数，PRD需写明返回计数口径而非报错(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
