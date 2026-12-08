---
schema_version: 1
id: FINANCE-RULE-577
type: business-rule
title: system-overview · jd-sep（老架构全功能平台…
domain: finance
tags:
- system-overview
- jd-sep（老架构全功能平台 + 兑换
- jd-sep
- finance
- finance:system-overview.md#jd-sep（老架构全功能平台 + 兑换枢纽）[arch:jd-sep]
summary: jd-sep（老架构全功能平台 + 兑换枢纽）jd-sep
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#jd-sep（老架构全功能平台 + 兑换枢纽）[arch:jd-sep]
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#jd-sep（老架构全功能平台 + 兑换枢纽）[arch:jd-sep]
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 62
  legacy_end_line: 74
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: jd-sep（老架构全功能平台 + 兑换枢纽）[arch:jd-sep]
  conclusion: jd-sep（老架构全功能平台 + 兑换枢纽）jd-sep
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · jd-sep（老架构全功能平台…

## 定义
jd-sep（老架构全功能平台 + 兑换枢纽）jd-sep

## 结构
##### jd-sep（老架构全功能平台 + 兑换枢纽）[arch:jd-sep]

> jd-sep 不是单体：它是 22 模块 monorepo，产出 7 个独立部署单元（核心枢纽后端 + 运营后台 + 商家后台 + C 端 + MQ + 定时 + 泛化网关）。兑换入口在此，按灰度白名单分流走老链路或转发新架构。部署单元详情见 `architecture/overview.md`。[from:代码]

| 模块群 | 状态 | 说明 |
|--------|------|------|
| 交易（兑换/订单/支付/履约）| 运行中 | 全量能力，多步硬编排（约 34 步，代码注释编号止于 29）+ 多租户扩展点 |
| 商品/库存/活动 | 运行中 | 数据源（master），fin-pm 只读获取 |
| 积分账户/积分渠道/台账 | 运行中 | 渠道适配选择层 + 返利风控 + 多后端扣分 |
| 商铺运营（商户/供应商/客户）| 运行中 | 商户体系 |
| 平台配置（多租户 SaaS）| 运行中 | PaaS 多租户能力 |
| 管理后台（运营/商家）| 运行中 | 运营与商家工具 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#jd-sep（老架构全功能平台 + 兑换枢纽）[arch:jd-sep]` |
