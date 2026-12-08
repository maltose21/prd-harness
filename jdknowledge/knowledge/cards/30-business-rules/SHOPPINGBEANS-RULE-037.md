---
schema_version: 1
id: SHOPPINGBEANS-RULE-037
type: business-rule
title: 退款消息来源类型白名单是DUCC配置项，新增来源=配置加值
domain: shoppingbeans
tags:
- 退款消息来源类型白名单是DUCC配置项
- 新增来源=配置加值
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
summary: 退款完成消息的来源类型白名单是 DUCC 配置项（ duccWorkerConfig.getRefundFromSource() 逗号分隔列表），非硬编码枚举；消息处理同时要求退款状态为 13（退款完成）。新增来源类型=配置加值，无代码改造
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#退款消息来源配置-代码真相
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R033
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 50
  legacy_end_line: 50
  last_verified_basis: legacy_last_verified
  code_anchor: OrderTaskWorkServiceImpl.checkRefundFromSource
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: 退款消息来源配置-代码真相
  conclusion: 退款完成消息的来源类型白名单是 DUCC 配置项（ duccWorkerConfig.getRefundFromSource() 逗号分隔列表），非硬编码枚举；消息处理同时要求退款状态为 13（退款完成）。新增来源类型=配置加值，无代码改造
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退款消息来源类型白名单是DUCC配置项，新增来源=配置加值

## 定义
退款完成消息的来源类型白名单是 DUCC 配置项（ duccWorkerConfig.getRefundFromSource() 逗号分隔列表），非硬编码枚举；消息处理同时要求退款状态为 13（退款完成）。新增来源类型=配置加值，无代码改造

## 结构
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
