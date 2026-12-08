---
schema_version: 1
id: FINANCE-RULE-030
type: business-rule
title: jifen-soa · business-rules · 业务规则…
domain: finance
tags:
- business-rules
- 业务规则要点
- finance
- jifen-soa:business-rules#业务规则要点
summary: 业务规则要点 - [jifen-soa-R001] JingBeanRpcManagerServiceImpl.deduct ：扣除京豆是独立能力，业务请求进入后按账户与活动信息生成扣减结果，不能把普通发豆与扣豆混作一个动作(last
  verified:2026-11-02)。 - [jifen-soa-R002]…
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jifen-soa-R001] JingBeanRpcManagerServiceImpl.deduct ：扣除京豆是独立能力，业务请求进入后按账户与活动信息生成扣减结果，不能把普通发豆与扣豆混作一个动作(last
    verified:2026-11-02)。 - [jifen-soa-R002]…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · business-rules · 业务规则…

## 定义
业务规则要点 - [jifen-soa-R001] JingBeanRpcManagerServiceImpl.deduct ：扣除京豆是独立能力，业务请求进入后按账户与活动信息生成扣减结果，不能把普通发豆与扣豆混作一个动作(last verified:2026-11-02)。 - [jifen-soa-R002]…

## 结构
#### 业务规则要点

- [jifen-soa-R001] `JingBeanRpcManagerServiceImpl.deduct`：扣除京豆是独立能力，业务请求进入后按账户与活动信息生成扣减结果，不能把普通发豆与扣豆混作一个动作(last_verified:2026-11-02)。
- [jifen-soa-R002] `JingBeanRpcManagerServiceImpl.enforceConsume`：强制扣除有单独入口，适用于普通扣减规则不完全覆盖但业务仍要求消费京豆的场景，PRD 需单列权限和失败口径(last_verified:2026-11-02)。
- [jifen-soa-R003] `JingBeanRpcManagerServiceImpl.rollbackeBeans`：回滚与扣除分离处理，逆向需求必须说明原交易、用户和回滚原因，避免无原单冲正(last_verified:2026-11-02)。
- [jifen-soa-R004] `JingBeanCommonRpcServiceImpl.reverseBeansQueryForOrderId`：按订单查询逆向可退京豆量，退款类需求要先查可退数量再发起回滚(last_verified:2026-11-02)。
- [jifen-soa-R005] `JingBeanQueryRpcServiceImpl.daysToYearsEndExpiresBeans`：过期查询覆盖"近 N 天（DUCC 配置 getExpireDaysNumConfig，非硬编码）到年底"的过期豆，过期提醒类需求不能只按单日余额理解(last_verified:2026-11-02)。
- [jifen-soa-R006] `BeanDeductionRuleQueryApiImpl.queryUserPinRuleDetail`：抵扣规则存在 pin 维度明细，PRD 涉及用户能否用豆时需考虑用户维度黑白名单/授权(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#业务规则要点` |
