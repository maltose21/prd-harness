---
schema_version: 1
id: SEP-RULE-081
type: business-rule
title: jposMiddleware · business-rules ·…（3）
domain: sep
tags:
- business-rules
- TRD-批次4-jposMiddleware
- sep
- jposMiddleware:business-rules#TRD-批次4-jposMiddleware
summary: '[TRD-批次4-jposMiddleware] - [jposMiddleware-R007] BeanQueryJsfFacadeImpl.queryUserBeanSummary ：余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam
  入参承接pin等参数，异常分JingB…'
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware:business-rules#TRD-批次4-jposMiddleware
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次4
  repo: jposMiddleware
  rule_type: section
  trigger: TRD-批次4-jposMiddleware
  conclusion: '[TRD-批次4-jposMiddleware] - [jposMiddleware-R007] BeanQueryJsfFacadeImpl.queryUserBeanSummary ：余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam
    入参承接pin等参数，异常分JingB…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · business-rules ·…（3）

## 定义
[TRD-批次4-jposMiddleware] - [jposMiddleware-R007] BeanQueryJsfFacadeImpl.queryUserBeanSummary ：余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam 入参承接pin等参数，异常分JingB…

## 结构
#### [TRD-批次4-jposMiddleware]

- [jposMiddleware-R007] `BeanQueryJsfFacadeImpl.queryUserBeanSummary`：余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam>入参承接pin等参数，异常分JingBeanException和通用异常记录(来源:TRD-2025-Q3-余额汇总查询接口,代码已验证BeanQueryJsfFacadeImpl.queryUserBeanSummary,last_verified:2026-09-06)。
- [jposMiddleware-R008] `PersonDetailController.getDetail`：PC明细查询会补site、callerId、businessId、key、domain和languageType并生成签名后调用detailBeans(来源:TRD-2025-其他-PC前后端分离,代码已验证PersonDetailController.getDetail,last_verified:2026-09-06)。
- [jposMiddleware-R009] `JosController.balanceBeans`：对外余额扣减/查询类请求需要通过门面统一转换后调用底层points服务，不能在PC前后端分离中绕过门面(来源:TRD-2025-其他-PC前后端分离,代码已验证JosController.balanceBeans,last_verified:2026-09-06)。
- [jposMiddleware-R010] TRD-2025-Q2-32规则：PC京豆页“不展示流水总条数”新增NoCount类查询能力，上线文档要求SDK先发版、服务端分批发布并观察UMP（2026-11 已代码确认落地，见 [jposMiddleware-R014]）(来源:TRD-2025-Q2-32,代码已确认JingBeanJsfFacadeImpl.detailBeansNoCnt,last_verified:2026-11-02)。
- [jposMiddleware-R011] TRD-2026-H1-6规则：积分加油站需治理WQ老登录态接口，color网关接口使用网关pin，非color接口替换新JSF登录态校验(来源:TRD-2026-H1-6-加油站登录态验签,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware` |
