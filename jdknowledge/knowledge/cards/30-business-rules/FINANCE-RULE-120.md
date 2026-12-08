---
schema_version: 1
id: FINANCE-RULE-120
type: business-rule
title: 核心接口已全流程接入业务日志，排查类需求按场景标签查日志
domain: finance
tags:
- 核心接口已全流程接入业务日志
- 排查类需求按场景标签查日志
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 资产交易支付/退款、积分转京豆、京豆抵扣试算、规则计算拆分、查询失败订单等核心接口已全流程接入业务日志，成功与失败均记录实际响应码和耗时，日志异常不影响主流程；排查类需求(到账延迟、试算失败、兑换失败)可按场景标签查业务日志定位，PRD不用再单独设计排查打点(代码同步2026-11-jingbean-core,las…
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R025
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 47
  legacy_end_line: 47
  last_verified_basis: legacy_last_verified
  code_anchor: BizLogUtils.recordBizLogData
  source: code
  repo: jingbean-core
  rule_type: rule
  trigger: 代码同步2026-11-jingbean-core
  conclusion: 资产交易支付/退款、积分转京豆、京豆抵扣试算、规则计算拆分、查询失败订单等核心接口已全流程接入业务日志，成功与失败均记录实际响应码和耗时，日志异常不影响主流程；排查类需求(到账延迟、试算失败、兑换失败)可按场景标签查业务日志定位，PRD不用再单独设计排查打点(代码同步2026-11-jingbean-core,las…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 核心接口已全流程接入业务日志，排查类需求按场景标签查日志

## 定义
资产交易支付/退款、积分转京豆、京豆抵扣试算、规则计算拆分、查询失败订单等核心接口已全流程接入业务日志，成功与失败均记录实际响应码和耗时，日志异常不影响主流程；排查类需求(到账延迟、试算失败、兑换失败)可按场景标签查业务日志定位，PRD不用再单独设计排查打点(代码同步2026-11-jingbean-core,las…

## 结构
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
