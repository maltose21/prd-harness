---
schema_version: 1
id: SEP-RULE-060
type: business-rule
title: 活动商品人群包开关三态：未传不改 extInfo，开启原样保留，明…
domain: sep
tags:
- 活动商品人群包开关三态：未传不改 extInfo
- 开启原样保留
- 明确关闭时仅删除 exchangeRestriction 并以空 Map 覆盖清列；其他扩展键保留。API ActivityWare 增加 extInfo 以透出该配置。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 活动商品人群包开关三态：未传不改 extInfo，开启原样保留，明确关闭时仅删除 exchangeRestriction 并以空 Map 覆盖清列；其他扩展键保留。API ActivityWare 增加 extInfo 以透出该配置。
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
  legacy_id: jd-sep-R044
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 64
  legacy_end_line: 64
  last_verified_basis: legacy_last_verified
  code_anchor: ShopHandlerUtilService.cleanExtInfoOnRestrictionOff
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-12-08-jd-sep
  conclusion: 活动商品人群包开关三态：未传不改 extInfo，开启原样保留，明确关闭时仅删除 exchangeRestriction 并以空 Map 覆盖清列；其他扩展键保留。API ActivityWare 增加 extInfo
    以透出该配置。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动商品人群包开关三态：未传不改 extInfo，开启原样保留，明…

## 定义
活动商品人群包开关三态：未传不改 extInfo，开启原样保留，明确关闭时仅删除 exchangeRestriction 并以空 Map 覆盖清列；其他扩展键保留。API ActivityWare 增加 extInfo 以透出该配置。

## 结构
- [jd-sep-R044] `ShopHandlerUtilService.cleanExtInfoOnRestrictionOff`：活动商品人群包开关三态：未传不改 extInfo，开启原样保留，明确关闭时仅删除 exchangeRestriction 并以空 Map 覆盖清列；其他扩展键保留。API ActivityWare 增加 extInfo 以透出该配置。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/utilService/ShopHandlerUtilService.java:530#ShopHandlerUtilService.cleanExtInfoOnRestrictionOff；jd-sep:jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java:330#ActivityWare.extInfo,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-12-08-jd-sep` |
