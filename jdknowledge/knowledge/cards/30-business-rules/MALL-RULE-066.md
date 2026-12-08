---
schema_version: 1
id: MALL-RULE-066
type: business-rule
title: point-shop-sep · business-rules ·…
domain: mall
tags:
- business-rules
- 业务规则要点
- mall
- point-shop-sep:business-rules#业务规则要点
summary: 业务规则要点 - [point-shop-sep-R001] ExportApiController.exchangeScore ：外部通兑接口可发起积分兑换(last verified:2026-11-02)。 - [point-shop-sep-R002]
  ExportApiController.queryUse…
confidence: tentative
source_refs:
- applications/point-shop-sep/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-shop-sep:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/point-shop-sep/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: point-shop-sep
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [point-shop-sep-R001] ExportApiController.exchangeScore ：外部通兑接口可发起积分兑换(last verified:2026-11-02)。 -
    [point-shop-sep-R002] ExportApiController.queryUse…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# point-shop-sep · business-rules ·…

## 定义
业务规则要点 - [point-shop-sep-R001] ExportApiController.exchangeScore ：外部通兑接口可发起积分兑换(last verified:2026-11-02)。 - [point-shop-sep-R002] ExportApiController.queryUse…

## 结构
#### 业务规则要点

- [point-shop-sep-R001] `ExportApiController.exchangeScore`：外部通兑接口可发起积分兑换(last_verified:2026-11-02)。
- [point-shop-sep-R002] `ExportApiController.queryUserInfoByPhoneNum`：兑鸥接口支持手机号查用户信息，隐私和授权需写清(last_verified:2026-11-02)。
- [point-shop-sep-R003] `ScoreExchangeProviderServiceImpl.exchangeOperateAsync`：通兑兑换存在异步操作和延迟订单处理(last_verified:2026-11-02)。
- [point-shop-sep-R004] `ScoreExchangeProviderServiceImpl.queryScoreExchangeList`：通兑单记录可查询(last_verified:2026-11-02)。
- [point-shop-sep-R005] `UserScoreProviderServiceImpl.queryUserScoreBalance`：用户积分余额通过 provider 查询(last_verified:2026-11-02)。
- [point-shop-sep-R006] `ScoreOperateRpcServiceImpl.rollBackScore`：积分回滚按操作类型区分扣减和增加(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-shop-sep/system_facts/business-rules.md#业务规则要点` |
