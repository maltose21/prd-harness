---
schema_version: 1
id: SEP-RULE-013
type: business-rule
title: jd-sep · business-rules · 业务规则要点
domain: sep
tags:
- business-rules
- 业务规则要点
- sep
- jd-sep:business-rules#业务规则要点
summary: 业务规则要点 - [jd-sep-R001] ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRule ：兑换订单限制新开关按规则判断，PRD
  涉及限制要明确走新/老规则(last verified:2026-11-02)。 -…
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jd-sep
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jd-sep-R001] ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRule ：兑换订单限制新开关按规则判断，PRD
    涉及限制要明确走新/老规则(last verified:2026-11-02)。 -…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · business-rules · 业务规则要点

## 定义
业务规则要点 - [jd-sep-R001] ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRule ：兑换订单限制新开关按规则判断，PRD 涉及限制要明确走新/老规则(last verified:2026-11-02)。 -…

## 结构
#### 业务规则要点

- [jd-sep-R001] `ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRule`：兑换订单限制新开关按规则判断，PRD 涉及限制要明确走新/老规则(last_verified:2026-11-02)。
- [jd-sep-R002] `ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRuleOld`：老限制开关仍存在，兼容需求不能只看新链路(last_verified:2026-11-02)。
- [jd-sep-R003] `SepShopExchangeServiceImpl.cancelExchange`：商家侧取消兑换是独立能力，需写取消条件和后续积分/库存处理(last_verified:2026-11-02)。
- [jd-sep-R004] `ExchangeWareHandler.checkSwitchRule`：提交兑换按业务类型和活动商品等规则分流新老链路(last_verified:2026-11-02)。
- [jd-sep-R005] `ShopHandlerUtilService.checkBusinessCancelNotRollbackStock`：部分业务组支持取消不退库存，取消需求必须写库存归还口径(last_verified:2026-11-02)。
- [jd-sep-R006] `SepShopScoreOperateServiceImpl.consumeRollBackScore`：积分消费回滚通过积分操作服务，非京豆积分不能直接按京豆回滚写(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#业务规则要点` |
