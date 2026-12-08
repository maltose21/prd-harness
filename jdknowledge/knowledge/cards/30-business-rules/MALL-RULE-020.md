---
schema_version: 1
id: MALL-RULE-020
type: business-rule
title: 保留原回滚职责，补充：积分回滚参数在 exchangeOrderI…
domain: mall
tags:
- 保留原回滚职责
- 补充：积分回滚参数在 exchangeOrderId 非空时设置 businessBill1=EXCHANGE_ID+exchangeOrderId+"_BACK"。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 新积分商城积分扣减回滚存在独立网关，取消/失败回滚需求需说明第二业务单号和回滚方向；本次增量：保留原回滚职责，补充：积分回滚参数在 exchangeOrderId 非空时设置 businessBill1=EXCHANGE ID+exchangeOrderId+"
  BACK"。
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R017
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 30
  legacy_end_line: 30
  last_verified_basis: legacy_last_verified
  code_anchor: PointGatewayImpl.rollBackScore
  source: TRD-批次1
  repo: fin-point-mall
  rule_type: rule
  trigger: TRD-批次1-fin-point-mall
  conclusion: 新积分商城积分扣减回滚存在独立网关，取消/失败回滚需求需说明第二业务单号和回滚方向；本次增量：保留原回滚职责，补充：积分回滚参数在 exchangeOrderId 非空时设置 businessBill1=EXCHANGE
    ID+exchangeOrderId+" BACK"。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 保留原回滚职责，补充：积分回滚参数在 exchangeOrderI…

## 定义
新积分商城积分扣减回滚存在独立网关，取消/失败回滚需求需说明第二业务单号和回滚方向；本次增量：保留原回滚职责，补充：积分回滚参数在 exchangeOrderId 非空时设置 businessBill1=EXCHANGE ID+exchangeOrderId+" BACK"。

## 结构
- [fin-point-mall-R017] `PointGatewayImpl.rollBackScore`:新积分商城积分扣减回滚存在独立网关，取消/失败回滚需求需说明第二业务单号和回滚方向；本次增量：保留原回滚职责，补充：积分回滚参数在 exchangeOrderId 非空时设置 businessBill1=EXCHANGE_ID+exchangeOrderId+"_BACK"。(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证PointGatewayImpl.rollBackScore+代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/score/converter/ScoreParamConverter.java:78#ScoreParamConverter 回滚参数转换,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#TRD-批次1-fin-point-mall` |
