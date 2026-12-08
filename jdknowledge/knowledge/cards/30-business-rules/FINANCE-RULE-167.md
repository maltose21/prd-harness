---
schema_version: 1
id: FINANCE-RULE-167
type: business-rule
title: 退款超发校验已退额在明细归档时在线+历史合并统计，防漏算多退；仅N…
domain: finance
tags:
- 退款超发校验已退额在明细归档时在线+历史合并统计
- 防漏算多退；仅New冲正链路生效
- 回滚
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: 退款超发校验的"已退额"在明细被归档时需在线表+历史库合并统计（archived 信号为 true 才补查历史库，正常单子零历史库开销），否则漏算已退额导致超发校验失效多退；在线表 SQL 带 ifnull 防全量归档空集 NPE。仅
  New 冲正链路生效，老链路/退款链路仍只查在线表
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
  legacy_id: marketingbeans-R031
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 59
  legacy_end_line: 59
  last_verified_basis: legacy_last_verified
  code_anchor: SingleChargeBackTaskNewServiceImpl.queryRetiredMarketingAmount
  source: code
  repo: marketingbeans
  rule_type: rule
  trigger: 代码同步2026-11-marketingbeans
  conclusion: 退款超发校验的"已退额"在明细被归档时需在线表+历史库合并统计（archived 信号为 true 才补查历史库，正常单子零历史库开销），否则漏算已退额导致超发校验失效多退；在线表 SQL 带 ifnull 防全量归档空集
    NPE。仅 New 冲正链路生效，老链路/退款链路仍只查在线表
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退款超发校验已退额在明细归档时在线+历史合并统计，防漏算多退；仅N…

## 定义
退款超发校验的"已退额"在明细被归档时需在线表+历史库合并统计（archived 信号为 true 才补查历史库，正常单子零历史库开销），否则漏算已退额导致超发校验失效多退；在线表 SQL 带 ifnull 防全量归档空集 NPE。仅 New 冲正链路生效，老链路/退款链路仍只查在线表

## 结构
- [marketingbeans-R031] `SingleChargeBackTaskNewServiceImpl.queryRetiredMarketingAmount`：退款超发校验的"已退额"在明细被归档时需在线表+历史库合并统计（archived 信号为 true 才补查历史库，正常单子零历史库开销），否则漏算已退额导致超发校验失效多退；在线表 SQL 带 ifnull 防全量归档空集 NPE。仅 New 冲正链路生效，老链路/退款链路仍只查在线表(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#代码同步2026-11-marketingbeans` |
