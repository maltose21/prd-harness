---
schema_version: 1
id: FINANCE-RULE-168
type: business-rule
title: 退单计算命中归档且在线查空时应退余额全额计过期额，过期不发豆，三处…
domain: finance
tags:
- 退单计算命中归档且在线查空时应退余额全额计过期额
- 过期不发豆
- 三处过期额统计准确
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
summary: 退单计算阶段在线未退明细查空且命中归档（archived=true）时，应退余额全额计入过期额 expiredAmount（过期不发豆），保证 charge back task/charge back detail/MQ 三处过期额统计准确；整批归档一批到位，部分归档由两批处理自愈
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
  legacy_id: marketingbeans-R032
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 60
  legacy_end_line: 60
  last_verified_basis: legacy_last_verified
  code_anchor: SingleChargeBackTaskNewServiceImpl.calculateChargeBackTask
  source: code
  repo: marketingbeans
  rule_type: rule
  trigger: 代码同步2026-11-marketingbeans
  conclusion: 退单计算阶段在线未退明细查空且命中归档（archived=true）时，应退余额全额计入过期额 expiredAmount（过期不发豆），保证 charge back task/charge back detail/MQ
    三处过期额统计准确；整批归档一批到位，部分归档由两批处理自愈
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退单计算命中归档且在线查空时应退余额全额计过期额，过期不发豆，三处…

## 定义
退单计算阶段在线未退明细查空且命中归档（archived=true）时，应退余额全额计入过期额 expiredAmount（过期不发豆），保证 charge back task/charge back detail/MQ 三处过期额统计准确；整批归档一批到位，部分归档由两批处理自愈

## 结构
- [marketingbeans-R032] `SingleChargeBackTaskNewServiceImpl.calculateChargeBackTask`：退单计算阶段在线未退明细查空且命中归档（archived=true）时，应退余额全额计入过期额 expiredAmount（过期不发豆），保证 charge_back_task/charge_back_detail/MQ 三处过期额统计准确；整批归档一批到位，部分归档由两批处理自愈(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#代码同步2026-11-marketingbeans` |
