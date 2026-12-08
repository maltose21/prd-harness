---
schema_version: 1
id: MALL-RULE-074
type: business-rule
title: point-shop-sep · business-rules ·…（3）
domain: mall
tags:
- business-rules
- TRD-批次1-point-shop-sep
- mall
- point-shop-sep:business-rules#TRD-批次1-point-shop-sep
summary: '[TRD-批次1-point-shop-sep] - [point-shop-sep-R007] ExportApiController.exchangeScore :外部通兑/京豆商城接入方可发起积分兑换，PRD需写清调用方、业务类型和兑换结果查询方式(来源:TRD-2026-H1-1-京豆商城设计,代码已验证Ex…'
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/business-rules.md#TRD-批次1-point-shop-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep:business-rules#TRD-批次1-point-shop-sep
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/business-rules.md
  legacy_line: 18
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次1
  repo: point-shop-sep
  rule_type: section
  trigger: TRD-批次1-point-shop-sep
  conclusion: '[TRD-批次1-point-shop-sep] - [point-shop-sep-R007] ExportApiController.exchangeScore :外部通兑/京豆商城接入方可发起积分兑换，PRD需写清调用方、业务类型和兑换结果查询方式(来源:TRD-2026-H1-1-京豆商城设计,代码已验证Ex…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep · business-rules ·…（3）

## 定义
[TRD-批次1-point-shop-sep] - [point-shop-sep-R007] ExportApiController.exchangeScore :外部通兑/京豆商城接入方可发起积分兑换，PRD需写清调用方、业务类型和兑换结果查询方式(来源:TRD-2026-H1-1-京豆商城设计,代码已验证Ex…

## 结构
#### [TRD-批次1-point-shop-sep]

- [point-shop-sep-R007] `ExportApiController.exchangeScore`:外部通兑/京豆商城接入方可发起积分兑换，PRD需写清调用方、业务类型和兑换结果查询方式(来源:TRD-2026-H1-1-京豆商城设计,代码已验证ExportApiController.exchangeScore；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R008] `ScoreOperateRpcServiceImpl.rollBackScore`:积分扣减回滚按业务参数执行，迁移新架构时必须保留扣减失败/取消场景的回滚路径(来源:TRD-2026-H2-3-汪贝古井贡酒迁移,代码已验证ScoreOperateRpcServiceImpl.rollBackScore；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R009] `UserScoreProviderServiceImpl.queryUserScoreBalance`:汪贝、古井贡酒店铺迁移新架构后需支持查询积分余额(来源:TRD-2026-H2-3-汪贝古井贡酒迁移,代码已验证UserScoreProviderServiceImpl.queryUserScoreBalance；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R010] `ScoreExchangeProviderServiceImpl.exchangeOperateAsync`:通兑兑换存在异步操作，PRD不可承诺所有兑换同步完成(来源:TRD-2025-Q3-7-积分商城重构订单日志接口,代码已验证ScoreExchangeProviderServiceImpl.exchangeOperateAsync；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R011] `ScoreExchangeProviderServiceImpl.queryScoreExchangeList`:新架构订单日志/兑换记录查询需支持分页查询兑换记录(来源:TRD-2025-Q3-7-新架构订单日志查询接口文档,代码已验证ScoreExchangeProviderServiceImpl.queryScoreExchangeList；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R012] `ExportApiController.queryUserInfoByPhoneNum`:异业手机号模式涉及手机号查用户能力，必须写明授权、脱敏和失败处理(来源:TRD-2026-H2-15-异业手机号模式,代码已验证ExportApiController.queryUserInfoByPhoneNum；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R013] `ScorePointsParam.rollbackSecondBusinessId`:积分回滚参数包含第二业务单号，跨系统回滚需保证业务单号可追溯(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScorePointsParam.rollbackSecondBusinessId,last_verified:2026-09-06)。
- [point-shop-sep-R014] `ScoreChannelServiceImpl`:积分渠道管理支撑通兑平台按渠道/积分池区分业务，PRD需写明渠道归属(来源:TRD-2025-Q3-7-积分商城重构系分,代码已验证ScoreChannelServiceImpl,last_verified:2026-09-06)。
- [point-shop-sep-R015] `ScorePoolProviderServiceImpl`:积分池充值/扣减类需求需说明积分池余额、冻结或对账影响(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScorePoolProviderServiceImpl,last_verified:2026-09-06)。
- [point-shop-sep-R016] `PointsBeanFactory`:外部积分供应商适配按pointsType、site、tenantId和businessGroup构造，缺配置会抛业务异常(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证PointsBeanFactory,last_verified:2026-09-06)。
- [point-shop-sep-R017] (已被TRD-2025-Q3-7-新架构订单日志查询接口文档覆盖，历史版本见TRD-2025-Q4-兑换虚拟组套系分；不重复写同名`ScoreExchangeProviderServiceImpl.queryScoreExchangeList`规则,last_verified:2026-09-06)。
- [point-shop-sep-R018] (已被TRD-2026-H2-3-汪贝古井贡酒迁移覆盖，历史版本见TRD-2025-Q4-更新库存幂等问题修复；不重复写同名`ScoreOperateRpcServiceImpl.rollBackScore`规则,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/business-rules.md#TRD-批次1-point-shop-sep` |
