---
schema_version: 1
id: COMMON-RULE-106
type: business-rule
title: thinking-patterns-framework · 零.一…
domain: common
tags:
- thinking-patterns-framework
- 零.一、需求类型→模式快查表
- common
- common:thinking-patterns-framework.md#零.一、需求类型→模式快查表
summary: 零.一、需求类型→模式快查表
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#零.一、需求类型→模式快查表
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#零.一、需求类型→模式快查表
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 22
  legacy_end_line: 41
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 零.一、需求类型→模式快查表
  conclusion: 零.一、需求类型→模式快查表
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 零.一…

## 定义
零.一、需求类型→模式快查表

## 结构
#### 零.一、需求类型→模式快查表

> 先按 `domains/finance/knowledge/requirement-type-spines.md` 判主类型（决策/状态流转/消费写/展示聚合/转移变体），再查必用模式。
> **2026-06-22 训练校准**：33篇积分商城 PRD 实证——**状态流转/逆向 + 消费写 + 库存** 是积分商城主体（与卡中台"决策类为主"相反）。下表已按积分商城真实分布补入 STK库存/CN逆向/AMEND 等专属因子。

| 需求类型 | 必用模式/因子 | 高概率 | 低概率 |
|---------|---------|-----------|-----------|
| 决策-新增商品/权益类型 | M1,M4,M16,M3 | M5,M6,M9,M11,VT1 | M15 |
| 决策-策略变更 | M4,M8,M12 | M5,M7,M4a,MS7/8 | M15 |
| 决策-新增场景/入口 | M1,M2,M4 | M7,M10,M17 | M3 |
| 决策(配置型)-活动/商品建档 | P8三层下放,P9,P10,AUTH | P1-7值域,逐项回扫(T/STK/C/TR) | M4,M6 |
| 决策-系统分工调整/架构迁移 | M9,M10,M11,MG,AUTH | M8,M12,回退开关 | M1 |
| **状态流转**(兑换下单/退单/过期退/订单状态) | SM,COMP,E3,M7,M17,**CN5-10逆向**,**STK3-4归还** | M3,M8,M9,CN6触发源,CN7效期断开 | M4,M6 |
| **消费写**(兑换提交/积分扣减/库存扣减) | IDEM(E6),**STK1-2,5,7库存**,CN1扣减顺序,CN2冲正,COMP,M9 | M10,SM,CN11跨域,TR8-10传标 | M4,M6,M7 |
| **展示聚合**(商品列表/库存/订单明细) | DISP1-11,M10,M9,M12 | M16,DISP11判定型字段 | M4,M5,M6 |
| **改单**(改地址/改要素,AMEND) | AM1-5,STK9跨仓,CN1 | C重计费,E6 | M4,M6 |
| **转移变体**(权益转赠/收礼/退回) | OW1-8(**OW5守恒,OW7风控**),SM,IDEM,CN5第6语义 | COMP,M9,CN8/CN10 | M4,M6 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#零.一、需求类型→模式快查表` |
