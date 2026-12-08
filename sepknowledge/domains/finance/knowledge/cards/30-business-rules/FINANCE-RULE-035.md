---
schema_version: 1
id: FINANCE-RULE-035
type: business-rule
title: 兑换入口统一在老架构核心枢纽，按白名单分两链路
domain: finance
tags:
- 跨模块
- 兑换入口统一在老架构核心枢纽，按白名单分两链路
- XM
- '8'
- 兑换入口统一在老架构核心枢纽
- 按白名单分两链路
- 新增
- 所有兑换请求
summary: XM-8 兑换入口统一在老架构核心枢纽，按白名单分两链路 新增 ：所有兑换请求（C 端/运营/商家入口）都先到 老架构核心枢纽 [arch:jd-sep]，由它按活动商品的灰度白名单决定走哪条链路——这是兑换类 PRD 的拓扑前提。[from:代码]
  链路 触发条件 在哪完成兑换 积分扣减路径 ------ ----…
confidence: tentative
source_refs:
- domains/finance/knowledge/cross-module-rules.md#cross-module-rules
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-XM-8
  legacy_type: cross_module
  legacy_path: domains/finance/knowledge/cross-module-rules.md
  legacy_line: 128
  legacy_end_line: 143
  last_verified_basis: legacy_index_generated_at
  rule_type: cross_module
  trigger: cross-module-rules
  conclusion: XM-8 兑换入口统一在老架构核心枢纽，按白名单分两链路 新增 ：所有兑换请求（C 端/运营/商家入口）都先到 老架构核心枢纽 [arch:jd-sep]，由它按活动商品的灰度白名单决定走哪条链路——这是兑换类 PRD
    的拓扑前提。[from:代码] 链路 触发条件 在哪完成兑换 积分扣减路径 ------ ----…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换入口统一在老架构核心枢纽，按白名单分两链路

## 定义
XM-8 兑换入口统一在老架构核心枢纽，按白名单分两链路 新增 ：所有兑换请求（C 端/运营/商家入口）都先到 老架构核心枢纽 [arch:jd-sep]，由它按活动商品的灰度白名单决定走哪条链路——这是兑换类 PRD 的拓扑前提。[from:代码] 链路 触发条件 在哪完成兑换 积分扣减路径 ------ ----…

## 结构
##### XM-8 兑换入口统一在老架构核心枢纽，按白名单分两链路
**新增**：所有兑换请求（C 端/运营/商家入口）都先到**老架构核心枢纽** [arch:jd-sep]，由它按活动商品的灰度白名单决定走哪条链路——这是兑换类 PRD 的拓扑前提。[from:代码]

| 链路 | 触发条件 | 在哪完成兑换 | 积分扣减路径 |
|------|---------|-------------|-------------|
| **Path A 老链路** | 活动商品在白名单外 | 核心枢纽内部多步编排自处理 [arch:jd-sep] | 多后端供应方按渠道选择：京豆租户 → 门面 → 京豆账本；非京豆租户 → 各自会员积分系统 |
| **Path B 新链路** | 活动商品命中白名单 | 核心枢纽转发给新架构兑换系统完成 [arch:fin-point-mall] | 兑换系统经门面扣分（不经老架构/发放中台）→ 京豆账本 |

- 旧版「用户 → 新架构 → 老架构」的方向是**错的**：方向是**用户 → 老架构核心枢纽（入口）→ 按白名单分流**，新链路是枢纽往外转发，不是用户直连新架构。[from:代码]
- 兑换单权威源正由老架构向新架构迁移中（灰度白名单 + 老架构反向查询新架构兑换单），写迁移类 PRD 必带回退开关 + 双写一致性（与零节「架构主旋律」、MG 迁移因子关联）。[from:代码]
- 两链路扣分对**京豆计价**场景的最终落点相同（都经门面 [arch:jifen-soa] 落京豆账本 [arch:jingbean-core]），差异在「在哪编排、走哪个扣分入口」；但老链路对非京豆租户落各自会员积分系统，并非所有扣分都进同一本京豆账（见 XM-4）。[from:代码]

---

#### 五、逆向退款/物流边界

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/cross-module-rules.md#cross-module-rules` |
