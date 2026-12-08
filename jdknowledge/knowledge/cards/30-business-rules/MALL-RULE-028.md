---
schema_version: 1
id: MALL-RULE-028
type: business-rule
title: BPinPlus业务组兑换需PLUS会员+Bpin企业购双资格，s…
domain: mall
tags:
- BPinPlus业务组兑换需PLUS会员+Bpin企业购双资格
- sendPay打标
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: BPinPlus 业务组（DUCC 配置清单）兑换需同时满足"PLUS会员"和"Bpin企业购用户"双重资格，任一不满足拦截提单；plus 业务组会员身份校验前置到提单校验链；BPinPlus 业务下单 sendPay 按 Bpin/企业购/政企集中开票/电子普票规则打标（0元单与非0元单标识不同）
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R024
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 40
  legacy_end_line: 40
  last_verified_basis: legacy_last_verified
  code_anchor: UserCheckHandler.doCheck
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: BPinPlus 业务组（DUCC 配置清单）兑换需同时满足"PLUS会员"和"Bpin企业购用户"双重资格，任一不满足拦截提单；plus 业务组会员身份校验前置到提单校验链；BPinPlus 业务下单 sendPay
    按 Bpin/企业购/政企集中开票/电子普票规则打标（0元单与非0元单标识不同）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# BPinPlus业务组兑换需PLUS会员+Bpin企业购双资格，s…

## 定义
BPinPlus 业务组（DUCC 配置清单）兑换需同时满足"PLUS会员"和"Bpin企业购用户"双重资格，任一不满足拦截提单；plus 业务组会员身份校验前置到提单校验链；BPinPlus 业务下单 sendPay 按 Bpin/企业购/政企集中开票/电子普票规则打标（0元单与非0元单标识不同）

## 结构
- [fin-point-mall-R024] `UserCheckHandler.doCheck`：BPinPlus 业务组（DUCC 配置清单）兑换需同时满足"PLUS会员"和"Bpin企业购用户"双重资格，任一不满足拦截提单；plus 业务组会员身份校验前置到提单校验链；BPinPlus 业务下单 sendPay 按 Bpin/企业购/政企集中开票/电子普票规则打标（0元单与非0元单标识不同）(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
