---
schema_version: 1
id: COMMON-INT-001
type: integration
title: backend-logic-checklists · 三、集成/对…
domain: common
tags:
- backend-logic-checklists
- 三、集成/对接类（依赖外部系统）
- common
- common:backend-logic-checklists.md#三、集成/对接类（依赖外部系统）
summary: 三、集成/对接类（依赖外部系统）
confidence: tentative
source_refs:
- common/knowledge/backend-logic-checklists.md#三、集成/对接类（依赖外部系统）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: common:backend-logic-checklists.md#三、集成/对接类（依赖外部系统）
  legacy_type: section
  legacy_path: common/knowledge/backend-logic-checklists.md
  legacy_line: 63
  legacy_end_line: 80
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# backend-logic-checklists · 三、集成/对…

## 定义
三、集成/对接类（依赖外部系统）

## 结构
#### 三、集成/对接类（依赖外部系统）

**触发**：功能点依赖京东支付平台/ERP/伊藤库存/风控/消息系统等**外部系统**，跨系统调用或接收外部回调。
**主类型归属**：跨类型，对应新建 **INT1-INTn** 因子族（域）；序列含外部实扣时叠加 CN11。

| # | 可勾判据 | 怎么判「缺」 | 缺了谁会受伤 |
|---|---------|-------------|-------------|
| 1 | **幂等键（对外调用）** | 对外部系统的写调用（下单/扣款/发货）用什么幂等键防重（INT1）。无 → 缺 | 资损（外部系统重复扣款/重复发货） |
| 2 | **超时/重试/熔断** | 外部调用超时怎么办、重试几次、退避策略、熔断阈值（INT2）。只写"调用外部接口"无超时策略 → 缺 | 雪崩（外部慢→本系统线程池被拖垮） |
| 3 | **降级兜底** | 外部系统不可用时的兜底（降级开关/默认值/排队重试/直接拦截）（INT3）。无 → 缺 | 用户（外部一挂，本功能整体不可用） |
| 4 | **回调验签/去重/乱序** | 接收外部回调时是否验签防伪造、去重防重放、处理乱序（先到的后置状态被后到的旧状态覆盖）（INT4）。无 → 缺 | 资损/状态错乱（伪造回调骗过发货/旧状态覆盖新状态） |
| 5 | **对账** | 与外部系统的数据一致性怎么对（定时对账/差异处理）（INT5）。跨系统写无对账 → 缺 | 钱货不一致（本系统认为成功、外部认为失败） |
| 6 | **★伊藤影响自查** | 涉库存/活动商品/兑换时，是否自查"影响伊藤吗"（伊藤有独立库存预占/归还/同步链路 + 父子店库存为0特殊处理，见 [业务线一视同仁·唯伊藤必查]）。无自查结论 → 缺 | 伊藤库存链路（外部库存系统对接被漏，超卖/占用不释放） |

> **加强判据（钱货一致专项）**：序列里含"外部现金支付"这类外部实扣步骤时，必以**外部回调为实扣分界、以外部超时收口**（CN11）——本系统不能自己认为成功就扣积分。缺 CN11 = 判据1/5 未达标（钱货不一致）。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/backend-logic-checklists.md#三、集成/对接类（依赖外部系统）` |
