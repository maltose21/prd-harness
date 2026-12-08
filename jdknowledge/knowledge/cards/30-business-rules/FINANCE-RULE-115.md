---
schema_version: 1
id: FINANCE-RULE-115
type: business-rule
title: jingbean-core · business-rules ·…（6）
domain: finance
tags:
- business-rules
- 代码同步2026-11-jingbean-core
- finance
- jingbean-core:business-rules#代码同步2026-11-jingbean-core
summary: '[代码同步2026-11-jingbean-core] - [jingbean-core-R021] BeanDeductionRuleBaseService.splitBeanToSingleSku ：抵扣拆分支持费项维度三级拆分——先整单拆到SKU、再每个SKU的普通豆/营销豆拆到费项；调用方在SKU入参传费项列…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core:business-rules#代码同步2026-11-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 41
  legacy_end_line: 47
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-core
  rule_type: section
  trigger: 代码同步2026-11-jingbean-core
  conclusion: '[代码同步2026-11-jingbean-core] - [jingbean-core-R021] BeanDeductionRuleBaseService.splitBeanToSingleSku ：抵扣拆分支持费项维度三级拆分——先整单拆到SKU、再每个SKU的普通豆/营销豆拆到费项；调用方在SKU入参传费项列…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · business-rules ·…（6）

## 定义
[代码同步2026-11-jingbean-core] - [jingbean-core-R021] BeanDeductionRuleBaseService.splitBeanToSingleSku ：抵扣拆分支持费项维度三级拆分——先整单拆到SKU、再每个SKU的普通豆/营销豆拆到费项；调用方在SKU入参传费项列…

## 结构
#### [代码同步2026-11-jingbean-core]

- [jingbean-core-R021] `BeanDeductionRuleBaseService.splitBeanToSingleSku`：抵扣拆分支持费项维度三级拆分——先整单拆到SKU、再每个SKU的普通豆/营销豆拆到费项；调用方在SKU入参传费项列表(费项类型/金额/uuid)，费项金额非正不参与拆分，无费项的SKU跳过费项拆分仍返回SKU级结果，拆分结果每个SKU金额带费项明细清单；涉及费项口径(如券/豆混抵、价格分摊)的PRD必须写清费项拆分边界(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。
- [jingbean-core-R022] `BeanSplitUtil.splitAmountToNormalAndMarket`：金额拆分统一走两步算法——第一步按"普通豆+营销豆"总数拆到各目标(SKU或费项)，第二步按剩余普通豆/营销豆逐个目标二次拆分，某一种豆拆完后剩余目标全部归另一种豆；拆分失败直接抛异常终止整单拆分而不是返回部分结果；全球购保留金额、子品平铺、按业务ID排序开关均在这一层透传，改拆分口径的PRD要核对这三项是否受影响(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。
- [jingbean-core-R023] `BeanDeductionRuleBaseService.buildSplitTargetFromSku`：拆分请求中商品的业务ID由系统生成"skuid_uuid"拼接格式，不再使用调用方传入的businessId；费项目标的业务ID为费项类型；金额分摊请求固定开启按业务ID排序；拆分结果按此规则回填商品业务ID——依赖拆分结果中业务ID做对账或落库的需求要按新格式解析，不能按旧的调用方传值口径(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。
- [jingbean-core-R024] `ConsumeCalcServiceImpl.getCustomerAccountVo`：抵扣试算统一按"对外余额"口径取数——普通豆余额+当年营销豆余额+跨年营销豆余额，用户不存在按余额0成功返回不报错；该查询走只读库路由(按pin分库)，与扣减写库分离，只读库延迟会影响试算余额口径；余额类PRD要区分"账本余额"与"对外可用余额"两个口径(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。
- [jingbean-core-R025] `BizLogUtils.recordBizLogData`：资产交易支付/退款、积分转京豆、京豆抵扣试算、规则计算拆分、查询失败订单等核心接口已全流程接入业务日志，成功与失败均记录实际响应码和耗时，日志异常不影响主流程；排查类需求(到账延迟、试算失败、兑换失败)可按场景标签查业务日志定位，PRD不用再单独设计排查打点(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core` |
