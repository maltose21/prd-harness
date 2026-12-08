---
schema_version: 1
id: SEP-RULE-059
type: business-rule
title: 老链路通下下单同样新增库存域 canLocateQqdSite=0…
domain: sep
tags:
- 老链路通下下单同样新增库存域 canLocateQqdSite=0
- 覆盖全业务组/订单类型；can.locate.qqd.site.enable 默认 true
- 关闭则不构建库存域参数。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 老链路通下下单同样新增库存域 canLocateQqdSite=0，覆盖全业务组/订单类型；can.locate.qqd.site.enable 默认 true，关闭则不构建库存域参数。
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-12-08-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R043
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 63
  legacy_end_line: 63
  last_verified_basis: legacy_last_verified
  code_anchor: JdPaasSubmitOrderServiceImpl.addStockParam
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-12-08-jd-sep
  conclusion: 老链路通下下单同样新增库存域 canLocateQqdSite=0，覆盖全业务组/订单类型；can.locate.qqd.site.enable 默认 true，关闭则不构建库存域参数。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 老链路通下下单同样新增库存域 canLocateQqdSite=0…

## 定义
老链路通下下单同样新增库存域 canLocateQqdSite=0，覆盖全业务组/订单类型；can.locate.qqd.site.enable 默认 true，关闭则不构建库存域参数。

## 结构
- [jd-sep-R043] `JdPaasSubmitOrderServiceImpl.addStockParam`：老链路通下下单同样新增库存域 canLocateQqdSite=0，覆盖全业务组/订单类型；can.locate.qqd.site.enable 默认 true，关闭则不构建库存域参数。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java:338#JdPaasSubmitOrderServiceImpl.addStockParam,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-12-08-jd-sep` |
