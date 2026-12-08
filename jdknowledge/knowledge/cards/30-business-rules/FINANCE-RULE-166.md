---
schema_version: 1
id: FINANCE-RULE-166
type: business-rule
title: 退单校验在线明细对不上时自动回查历史库合并比对，归档拆库任务兜底通…
domain: finance
tags:
- 退单校验在线明细对不上时自动回查历史库合并比对
- 归档拆库任务兜底通过不无限重试
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 退单任务校验阶段在线消费明细汇总与主流水不一致时，自动回查历史库（已归档明细）合并后再比对，归档拆库任务可自动兜底通过，不再无限重试；PRD 写退单链路时须包含"明细归档后在线查不全"的兜底口径
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#代码同步2026-11-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R030
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 58
  legacy_end_line: 58
  last_verified_basis: legacy_last_verified
  code_anchor: SingleChargeBackTaskNewServiceImpl.checkChargeBackData
  source: code
  repo: marketingbeans
  rule_type: rule
  trigger: 代码同步2026-11-marketingbeans
  conclusion: 退单任务校验阶段在线消费明细汇总与主流水不一致时，自动回查历史库（已归档明细）合并后再比对，归档拆库任务可自动兜底通过，不再无限重试；PRD 写退单链路时须包含"明细归档后在线查不全"的兜底口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退单校验在线明细对不上时自动回查历史库合并比对，归档拆库任务兜底通…

## 定义
退单任务校验阶段在线消费明细汇总与主流水不一致时，自动回查历史库（已归档明细）合并后再比对，归档拆库任务可自动兜底通过，不再无限重试；PRD 写退单链路时须包含"明细归档后在线查不全"的兜底口径

## 结构
- [marketingbeans-R030] `SingleChargeBackTaskNewServiceImpl.checkChargeBackData`：退单任务校验阶段在线消费明细汇总与主流水不一致时，自动回查历史库（已归档明细）合并后再比对，归档拆库任务可自动兜底通过，不再无限重试；PRD 写退单链路时须包含"明细归档后在线查不全"的兜底口径(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#代码同步2026-11-marketingbeans` |
