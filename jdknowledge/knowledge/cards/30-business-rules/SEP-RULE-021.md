---
schema_version: 1
id: SEP-RULE-021
type: business-rule
title: jd-sep · business-rules · TRD-批次1…
domain: sep
tags:
- business-rules
- TRD-批次1-jd-sep
- sep
- jd-sep:business-rules#TRD-批次1-jd-sep
summary: '[TRD-批次1-jd-sep] - [jd-sep-R007] ActivityWareBathAddService.bathAddActivityWare :京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，校验通过后落库(来源:TRD-2026-H1-1-京豆商城设计,代码已验证Activity…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep:business-rules#TRD-批次1-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 18
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: jd-sep
  rule_type: section
  trigger: TRD-批次1-jd-sep
  conclusion: '[TRD-批次1-jd-sep] - [jd-sep-R007] ActivityWareBathAddService.bathAddActivityWare :京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，校验通过后落库(来源:TRD-2026-H1-1-京豆商城设计,代码已验证Activity…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · business-rules · TRD-批次1…

## 定义
[TRD-批次1-jd-sep] - [jd-sep-R007] ActivityWareBathAddService.bathAddActivityWare :京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，校验通过后落库(来源:TRD-2026-H1-1-京豆商城设计,代码已验证Activity…

## 结构
#### [TRD-批次1-jd-sep]

- [jd-sep-R007] `ActivityWareBathAddService.bathAddActivityWare`:京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，校验通过后落库(来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityWareBathAddService.bathAddActivityWare,last_verified:2026-09-06)。
- [jd-sep-R008] `ActivityWareBathAddServiceImpl.bathAddActivityWare`:活动商品成本分摊信息需同步到缓存，供新架构下单读取和透传(来源:TRD-2026-H1-1-PRD和任务分工,代码已验证ActivityWareBathAddServiceImpl.bathAddActivityWare,last_verified:2026-09-06)。
- [jd-sep-R009] `ActivityMapper`:开启每日兑换时间段后，shop端创建活动需写入`enable_daily_exchange_time`和`daily_exchange_time_slots`(来源:TRD-2026-H1-1-京豆商城设计,代码已验证ActivityMapper,last_verified:2026-09-06)。
- [jd-sep-R010] `BusinessMapper`:租户维度维护是否开启每日兑换时间段和是否跳过sku来源校验(来源:TRD-2026-H1-1-京豆商城设计,代码已验证BusinessMapper,last_verified:2026-09-06)。
- [jd-sep-R011] `CancelExchangeHandler`:sepsoa取消兑换入参新增`rollbackType`，异步任务通过`taskData`向mall透传该字段(来源:TRD-2026-H1-5-取消兑换回滚标识,代码已验证CancelExchangeHandler,last_verified:2026-09-06)。
- [jd-sep-R012] `AreaValidateServiceImpl`:ERP订单库存验资调用`AreaStockStateExport.queryAreaStockStateGlobal`判断有货状态(来源:TRD-2025-Q3-17-ERP订单校验库存,代码已验证AreaValidateServiceImpl,last_verified:2026-09-06)。
- [jd-sep-R013] `ActivityWareMapper`:活动商品表读写`promo_cost_detail`、`jingbean_cost_detail`和开关字段，提报与缓存同步不能漏字段(来源:TRD-2025-Q3-7-积分商城重构系分,代码已验证ActivityWareMapper,last_verified:2026-09-06)。
- [jd-sep-R014] `ActivityController.doBatchAddActivityWare`:老后台批量添加活动商品入口仍存在，PLUS大促动态新增库存/商品配置需求需走后台批量能力边界(来源:TRD-2025-Q2-21-plus大促库存系分,代码已验证ActivityController.doBatchAddActivityWare,last_verified:2026-09-06)。
- [jd-sep-R015] `SepShopExchangeManageServiceImpl.batchAddBlacklist`:商城批量黑名单/限制类管理由sepsoa服务承接，需求需与活动商品配置分开描述(来源:TRD-2025-Q3-18-促销驳回和支持白底图,代码已验证SepShopExchangeManageServiceImpl.batchAddBlacklist,last_verified:2026-09-06)。
- [jd-sep-R016] `DataWalletServiceImpl.rollBackScore`:老积分商城资产回滚存在第三方积分回滚入口，取消/退积分需求需说明回滚失败处理(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证DataWalletServiceImpl.rollBackScore,last_verified:2026-09-06)。
- [jd-sep-R017] `JdGreenScoreServiceImpl.rollBackScore`:青绿/外部积分回滚按业务、兑换单和积分类型执行，异业迁移PRD需写明业务组与积分类型(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证JdGreenScoreServiceImpl.rollBackScore,last_verified:2026-09-06)。
- [jd-sep-R018] `ActivityWareBathAddServiceImpl.mergeWare`:活动商品新增/更新失败会记录失败日志，提报类PRD需写清失败提示和重试边界(来源:TRD-2025-Q3-18-促销驳回系分,代码已验证ActivityWareBathAddServiceImpl.mergeWare,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次1-jd-sep` |
