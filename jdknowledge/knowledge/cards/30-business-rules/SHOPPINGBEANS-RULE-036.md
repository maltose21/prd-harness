---
schema_version: 1
id: SHOPPINGBEANS-RULE-036
type: business-rule
title: admin.shoppingbeans.jd.local · bu…（4）
domain: shoppingbeans
tags:
- business-rules
- 退款消息来源配置-代码真相
- shoppingbeans
- admin.shoppingbeans.jd.local:business-rules#退款消息来源配置-代码真相
summary: '[退款消息来源配置-代码真相] - [admin.shoppingbeans.jd.local-R033] OrderTaskWorkServiceImpl.checkRefundFromSource ：退款完成消息的来源类型白名单是
  DUCC 配置项（ duccWorkerConfig.getRefundFromS…'
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#退款消息来源配置-代码真相
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:business-rules#退款消息来源配置-代码真相
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 48
  legacy_end_line: 51
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: section
  trigger: 退款消息来源配置-代码真相
  conclusion: '[退款消息来源配置-代码真相] - [admin.shoppingbeans.jd.local-R033] OrderTaskWorkServiceImpl.checkRefundFromSource ：退款完成消息的来源类型白名单是
    DUCC 配置项（ duccWorkerConfig.getRefundFromS…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · bu…（4）

## 定义
[退款消息来源配置-代码真相] - [admin.shoppingbeans.jd.local-R033] OrderTaskWorkServiceImpl.checkRefundFromSource ：退款完成消息的来源类型白名单是 DUCC 配置项（ duccWorkerConfig.getRefundFromS…

## 结构
#### [退款消息来源配置-代码真相]

- [admin.shoppingbeans.jd.local-R033] `OrderTaskWorkServiceImpl.checkRefundFromSource`：退款完成消息的来源类型白名单是 DUCC 配置项（`duccWorkerConfig.getRefundFromSource()` 逗号分隔列表），非硬编码枚举；消息处理同时要求退款状态为 13（退款完成）。新增来源类型=配置加值，无代码改造(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#退款消息来源配置-代码真相` |
