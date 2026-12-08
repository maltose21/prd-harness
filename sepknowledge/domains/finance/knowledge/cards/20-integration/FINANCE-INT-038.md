---
schema_version: 1
id: FINANCE-INT-038
type: integration
title: thinking-factors · 集成/对接类因子（INT）★…
domain: finance
tags:
- thinking-factors
- 集成/对接类因子（INT）★依赖外部系统
- CN11
- E2
- E6
- INT1
- INT2
- INT3
summary: 集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related:
- FINANCE-RULE-616
- FINANCE-RULE-650
- FINANCE-RULE-651
- FINANCE-RULE-653
- FINANCE-RULE-654
- FINANCE-RULE-639
fields:
  legacy_id: finance:thinking-factors.md#集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 250
  legacy_end_line: 267
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 集成/对接类因子（INT）★…

## 定义
集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★

## 结构
#### 集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★

积分商城大量能力跨系统协作（兑换扣款走京东支付平台、履约走 ERP、伊藤库存走外部库存系统、大促接风控、通知走消息系统）。当功能点**依赖外部系统调用或接收外部回调**时，逐项确认。集成类需求多是纯后端（无页面），走 `backend-logic-checklists.md` 第三节。

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| INT1 | 对外调用幂等键 | 对外部系统的写调用（下单/扣款/发货/追加库存）用什么幂等键防重复？外部重投/本系统重试时如何保证只生效一次？ | 外部系统重复扣款/重复发货，资损 |
| INT2 | 超时/重试/熔断 | 外部调用超时阈值多少？重试几次、退避策略？连续失败是否熔断？ | 外部慢→本系统线程池被拖垮，雪崩 |
| INT3 | 降级兜底 | 外部系统不可用时兜底什么（降级开关/默认值/排队重试/直接拦截）？降级期间用户可见什么？ | 外部一挂本功能整体不可用 |
| INT4 | 回调验签/去重/乱序 | 接收外部回调是否验签防伪造？去重防重放？处理乱序（旧状态回调覆盖新状态）？ | 伪造回调骗过发货/旧状态覆盖新状态 |
| INT5 | 跨系统对账 | 与外部系统的数据一致性怎么对（定时对账/差异处理/以谁为准）？ | 钱货不一致（本系统认成功、外部认失败） |

> **💡 INT 理想示例**（兑换接现金支付+履约）：如果 PM 写了会长这样 —— "调京东支付扣款以兑换订单号为幂等键（INT1），超时 3s 重试 2 次退避后熔断转人工（INT2）；支付平台不可用时兑换提交前置拦截并提示'支付繁忙稍后再试'、不预占库存（INT3）；接收支付成功回调验签 + 按订单号去重、乱序时以支付平台终态为准（INT4）；每日与支付平台对账，差异>0.1% 告警（INT5）。**以支付回调为积分实扣分界、支付超时收口**（CN11），本系统不自认成功就扣积分。"
> **⚠️ 伊藤专项（常驻必查）**：涉库存/活动商品/兑换的集成需求，必自查"影响伊藤吗"——伊藤有独立库存预占/归还/同步链路（外部库存系统对接）+ 父子店库存为0特殊处理。查出真影响=该问研发的真问题（涉外部约束），无影响写一句"已自查不影响伊藤"（见 AGENTS.md/CLAUDE.md 唯一例外·伊藤必查）。
> 🔗关联因子：INT1↔E6(幂等键)，INT2↔E2(降级)，INT4↔SM5(异步驱动/乱序)，INT5↔STK5(缓存主库对账同理)，INT↔CN11(序列含外部实扣以回调为分界)。与 STK/CN 的分工：STK/CN 管"本系统内库存/积分怎么扣"，INT 管"跨到外部系统那一跳怎么可靠"。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#集成/对接类因子（INT）★依赖外部系统：京东支付/ERP/伊藤库存/风控/消息★` |

关联卡：
- `FINANCE-RULE-616`
- `FINANCE-RULE-650`
- `FINANCE-RULE-651`
- `FINANCE-RULE-653`
- `FINANCE-RULE-654`
- `FINANCE-RULE-639`
