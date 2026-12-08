---
schema_version: 1
id: SETTLEMENT-RULE-012
type: business-rule
title: settlement · 12. 关键常量速查
domain: settlement
tags:
- '12.'
- 关键常量速查
- settlement
- settlement:12. 关键常量速查
summary: 12. 关键常量速查 常量 值 含义 来源 ------ ---- ---- ------ ORIGIN YHD 9 一号店渠道（单独核销路径） Constants.java L19 RF TYPE 301 退款/核销来源类型
  Constants.java L36 RF ID PREFIX "301 " 幂等键前缀(…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#12. 关键常量速查
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:12. 关键常量速查
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 309
  legacy_end_line: 329
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 12. 关键常量速查
  conclusion: 12. 关键常量速查 常量 值 含义 来源 ------ ---- ---- ------ ORIGIN YHD 9 一号店渠道（单独核销路径） Constants.java L19 RF TYPE 301 退款/核销来源类型
    Constants.java L36 RF ID PREFIX "301 " 幂等键前缀(…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 12. 关键常量速查

## 定义
12. 关键常量速查 常量 值 含义 来源 ------ ---- ---- ------ ORIGIN YHD 9 一号店渠道（单独核销路径） Constants.java L19 RF TYPE 301 退款/核销来源类型 Constants.java L36 RF ID PREFIX "301 " 幂等键前缀(…

## 结构
#### 12. 关键常量速查

| 常量 | 值 | 含义 | 来源 |
|------|----|----|------|
| `ORIGIN_YHD` | 9 | 一号店渠道（单独核销路径） | Constants.java L19 |
| `RF_TYPE` | 301 | 退款/核销来源类型 | Constants.java L36 |
| `RF_ID_PREFIX` | "301_" | 幂等键前缀(+orderId) | Constants.java L40 |
| `GIFT_CARD` | "giftCard" | 礼品卡策略 key | Constants.java L62 |
| `BRAND_CARD` | "brandCard" | 品牌卡策略 key | Constants.java L58 |
| `BRAND_CARD_NO_PREFIX` | "BRAND" | 品牌卡卡密前缀（路由判定） | Constants.java L24 |
| `HONG_BAO_SUCCESS_CODE` | 200 | 红包成功码 | Constants.java L153 |
| `HONG_BAO_CORRECT_SUCCESS_CODE` | 301 | 红包冲正成功码 | Constants.java L155 |
| `HONG_BAO_STATE_FROZEN` | 5 | 冻结/即买即用红包状态 | Constants.java L202 |
| `CONSUME_TYPE` | 3 | 红包核销类型（红包维度） | HongBaoConsumeServiceRpcImpl.java L51 |
| `THREAD_TIMEOUT` | 1000ms | 并行子任务获取超时 | UseGiftCardStrategy.java L110 |
| `SEND_TYPE_SELF_CHARGE` | "1" | 自充 | Constants.java L241 |
| `SEND_TYPE_CREDIT_CHARGE` | "5" | 信用充 | Constants.java L242 |
| `SEND_TYPE_MONTHLY_CREDIT_CHARGE` | "6" | 月卡代我充 | Constants.java L243 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#12. 关键常量速查` |
