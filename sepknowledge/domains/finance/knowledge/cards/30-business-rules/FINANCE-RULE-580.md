---
schema_version: 1
id: FINANCE-RULE-580
type: business-rule
title: system-overview · 京豆余额能力底座（积分扣减的真…
domain: finance
tags:
- system-overview
- 京豆余额能力底座（积分扣减的真正落点）
- finance
- finance:system-overview.md#京豆余额能力底座（积分扣减的真正落点）
summary: 京豆余额能力底座（积分扣减的真正落点）
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#京豆余额能力底座（积分扣减的真正落点）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#京豆余额能力底座（积分扣减的真正落点）
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 98
  legacy_end_line: 110
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 京豆余额能力底座（积分扣减的真正落点）
  conclusion: 京豆余额能力底座（积分扣减的真正落点）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · 京豆余额能力底座（积分扣减的真…

## 定义
京豆余额能力底座（积分扣减的真正落点）

## 结构
##### 京豆余额能力底座（积分扣减的真正落点）

> 积分商城所操作的「积分/京豆」，其余额能力由京豆生态提供。京豆计价场景的兑换扣减最终落到同一个账本 jingbean-core；老链路的非京豆租户（千喜/互动/万家等）扣减落各自会员积分系统，不汇入 jingbean-core。完整 23 仓见 `architecture/subsystem-registry.md` 第五节。[from:代码]

| 角色 | 系统 | 职责 |
|------|------|------|
| 账本（权威）| jingbean-core [arch:jingbean-core] | C 端用户京豆余额的**真正权威账本**：分表存储 + 乐观锁扣减（扣减影响行数为 0 即失败）；京豆计价场景的积分/京豆扣减最终落到这里（老链路非京豆租户落各自会员积分系统，不在此账本）|
| 门面（入口）| jifen-soa [arch:jifen-soa] | 积分商城调京豆的**对外入口**：把账本台账包装成业务化服务（发/扣/查/回滚）；**自身不持余额**，转调账本落账 |
| 预算池 | jpos.work | 维护**业务方发豆预算池**（额度记账/对账/报警）：只减不加、最终一致；是"发豆"侧的预算，不是 C 端用户余额 |

> ⚠️ jingbean-core 处于迁移半态：新写经统一支付平台接入，余额查询仍部分回老中台，"是否完全以 jingbean-core 为准"⚠️[待补]。
> ⚠️ 旧表述"用户 → fin-pm → jd-sep"方向、"积分中台外部黑盒"、"fin-pm 直连账本"均不准确：真实链路是**积分商城 → 门面 jifen-soa → 账本 jingbean-core**，fin-pm 的"直连"准确含义是不经 jd-sep、不经 sep-score，并非绕过门面。[from:代码]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#京豆余额能力底座（积分扣减的真正落点）` |
