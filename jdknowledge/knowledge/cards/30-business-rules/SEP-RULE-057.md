---
schema_version: 1
id: SEP-RULE-057
type: business-rule
title: jd-sep · business-rules · 代码同步202…（2）
domain: sep
tags:
- business-rules
- 代码同步2026-12-08-jd-sep
- sep
- jd-sep:business-rules#代码同步2026-12-08-jd-sep
summary: '[代码同步2026-12-08-jd-sep] - [jd-sep-R040] ActivityWareInventoryServiceImpl.retryStockJob ：定时追加库存支持单条失败重试：仅 Fail→Processing
  的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false…'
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
  legacy_id: jd-sep:business-rules#代码同步2026-12-08-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 60
  legacy_end_line: 65
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jd-sep
  rule_type: section
  trigger: 代码同步2026-12-08-jd-sep
  conclusion: '[代码同步2026-12-08-jd-sep] - [jd-sep-R040] ActivityWareInventoryServiceImpl.retryStockJob ：定时追加库存支持单条失败重试：仅 Fail→Processing
    的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · business-rules · 代码同步202…（2）

## 定义
[代码同步2026-12-08-jd-sep] - [jd-sep-R040] ActivityWareInventoryServiceImpl.retryStockJob ：定时追加库存支持单条失败重试：仅 Fail→Processing 的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false…

## 结构
#### [代码同步2026-12-08-jd-sep]

- [jd-sep-R040] `ActivityWareInventoryServiceImpl.retryStockJob`：定时追加库存支持单条失败重试：仅 Fail→Processing 的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false；异常或商品/活动不满足时回写 Fail、actualStock=0 和最新原因，避免停留 Processing。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareInventoryServiceImpl.java:114#ActivityWareInventoryServiceImpl.retryStockJob；jd-sep:jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:238#ActivitySupplementRecordMapper.claimForRetry,last_verified:2026-12-08)。
- [jd-sep-R043] `JdPaasSubmitOrderServiceImpl.addStockParam`：老链路通下下单同样新增库存域 canLocateQqdSite=0，覆盖全业务组/订单类型；can.locate.qqd.site.enable 默认 true，关闭则不构建库存域参数。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java:338#JdPaasSubmitOrderServiceImpl.addStockParam,last_verified:2026-12-08)。
- [jd-sep-R044] `ShopHandlerUtilService.cleanExtInfoOnRestrictionOff`：活动商品人群包开关三态：未传不改 extInfo，开启原样保留，明确关闭时仅删除 exchangeRestriction 并以空 Map 覆盖清列；其他扩展键保留。API ActivityWare 增加 extInfo 以透出该配置。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/utilService/ShopHandlerUtilService.java:530#ShopHandlerUtilService.cleanExtInfoOnRestrictionOff；jd-sep:jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java:330#ActivityWare.extInfo,last_verified:2026-12-08)。
- [jd-sep-R045] `WareCommonQueryListHandler.checkParam/doProcess`：通用商品分页列表 pageSize 超过 50 直接报“分页大小不支持”；批量转换按 businessType+categoryId 做类目缓存，避免同类目重复查询。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/WareCommonQueryListHandler.java:71#WareCommonQueryListHandler.checkParam/doProcess,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-12-08-jd-sep` |
