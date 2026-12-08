---
schema_version: 1
id: FINANCE-RULE-579
type: business-rule
title: system-overview · point-shop/sep-…
domain: finance
tags:
- system-overview
- point-shop/sep-score
- point-shop-sep-score
- finance
- finance:system-overview.md#point-shop/sep-score（积分发放/渠道/风控 SaaS 中台）[arch:point-shop-sep-score]
summary: point-shop/sep-score（积分发放/渠道/风控 SaaS 中台）point-shop-sep-score
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#point-shop/sep-score（积分发放/渠道/风控 SaaS 中台）[arch:point-shop-sep-score]
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#point-shop/sep-score（积分发放/渠道/风控 SaaS 中台）[arch:point-shop-sep-score]
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 85
  legacy_end_line: 97
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: point-shop/sep-score（积分发放/渠道/风控 SaaS 中台）[arch:point-shop-sep-score]
  conclusion: point-shop/sep-score（积分发放/渠道/风控 SaaS 中台）point-shop-sep-score
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · point-shop/sep-…

## 定义
point-shop/sep-score（积分发放/渠道/风控 SaaS 中台）point-shop-sep-score

## 结构
##### point-shop/sep-score（积分发放/渠道/风控 SaaS 中台）[arch:point-shop-sep-score]

> 独立 monorepo，11 模块（含多租户 PaaS 层）。**本系统不存余额**——标准租户（京兑）发放/扣减反向调 jd-sep 做实际原子操作。[from:代码]

| 模块 | 说明 |
|------|------|
| 积分发放 | 发放链路：黑名单→幂等→订单校验→积分计划→风控→发放/冻结→流水→清理 |
| 积分渠道（SaaS 规则层）| SaaS 侧积分发放规则渠道，与 jd-sep 渠道适配层不同层次 |
| 积分计划 | 发放计划配置 |
| 风控子系统 | 自有风控规则 + 黑名单 |
| 冻结 | 调防腐层做积分冻结 |
| 流水镜像 | 积分变更流水镜像 + 搜索索引 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#point-shop/sep-score（积分发放/渠道/风控 SaaS 中台）[arch:point-shop-sep-score]` |
