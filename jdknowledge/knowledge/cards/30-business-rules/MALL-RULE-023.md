---
schema_version: 1
id: MALL-RULE-023
type: business-rule
title: 补充设备缺失新口径：deviceInfoDTO 为 null 时营…
domain: mall
tags:
- 补充设备缺失新口径：deviceInfoDTO 为 null 时营销风控与 RCS 均不发起请求、直接放行并打 WARN；对象存在但 eid 为空仍请求风控；多 IP 仍取第一个。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 券包、京东寄件、京东健康问诊、京东读书、爱康国宾体检五类权益兑换提单前需过营销风控，命中风控即拦截并统一返回文案"活动太火爆啦没抢到"（P-7017）；每类权益有独立 DUCC 降级开关（默认不降级）和业务组白名单（默认 7007
  生活服务包）；风控超时或异常一律放行不拦截；风控请求携带用户PIN、设备信息、首个真实…
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R019
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 35
  legacy_end_line: 35
  last_verified_basis: legacy_last_verified
  code_anchor: RiskControlService.checkRiskForSubmitExchange
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: 券包、京东寄件、京东健康问诊、京东读书、爱康国宾体检五类权益兑换提单前需过营销风控，命中风控即拦截并统一返回文案"活动太火爆啦没抢到"（P-7017）；每类权益有独立 DUCC 降级开关（默认不降级）和业务组白名单（默认
    7007 生活服务包）；风控超时或异常一律放行不拦截；风控请求携带用户PIN、设备信息、首个真实…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 补充设备缺失新口径：deviceInfoDTO 为 null 时营…

## 定义
券包、京东寄件、京东健康问诊、京东读书、爱康国宾体检五类权益兑换提单前需过营销风控，命中风控即拦截并统一返回文案"活动太火爆啦没抢到"（P-7017）；每类权益有独立 DUCC 降级开关（默认不降级）和业务组白名单（默认 7007 生活服务包）；风控超时或异常一律放行不拦截；风控请求携带用户PIN、设备信息、首个真实…

## 结构
- [fin-point-mall-R019] `RiskControlService.checkRiskForSubmitExchange`：券包、京东寄件、京东健康问诊、京东读书、爱康国宾体检五类权益兑换提单前需过营销风控，命中风控即拦截并统一返回文案"活动太火爆啦没抢到"（P-7017）；每类权益有独立 DUCC 降级开关（默认不降级）和业务组白名单（默认 7007 生活服务包）；风控超时或异常一律放行不拦截；风控请求携带用户PIN、设备信息、首个真实IP（多IP逗号分隔取第一个）、手机号（有则传）和sku；本次增量：补充设备缺失新口径：deviceInfoDTO 为 null 时营销风控与 RCS 均不发起请求、直接放行并打 WARN；对象存在但 eid 为空仍请求风控；多 IP 仍取第一个。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/rights/service/impl/RiskControlService.java:113#RiskControlService.checkRiskForSubmitExchange/checkRcsRisk,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
