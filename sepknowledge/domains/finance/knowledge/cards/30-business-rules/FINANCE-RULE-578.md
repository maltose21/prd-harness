---
schema_version: 1
id: FINANCE-RULE-578
type: business-rule
title: system-overview · point-shop/sep（…
domain: finance
tags:
- system-overview
- point-shop/sep（跨事业群通
- point-shop-sep
- finance
- finance:system-overview.md#point-shop/sep（跨事业群通兑 + 积分操作防腐层 + 兑鸥接入）[arch:point-shop-sep]
summary: point-shop/sep（跨事业群通兑 + 积分操作防腐层 + 兑鸥接入）point-shop-sep
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#point-shop/sep（跨事业群通兑 + 积分操作防腐层 + 兑鸥接入）[arch:point-shop-sep]
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md#point-shop/sep（跨事业群通兑 + 积分操作防腐层 + 兑鸥接入）[arch:point-shop-sep]
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 75
  legacy_end_line: 84
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: point-shop/sep（跨事业群通兑 + 积分操作防腐层 + 兑鸥接入）[arch:point-shop-sep]
  conclusion: point-shop/sep（跨事业群通兑 + 积分操作防腐层 + 兑鸥接入）point-shop-sep
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview · point-shop/sep（…

## 定义
point-shop/sep（跨事业群通兑 + 积分操作防腐层 + 兑鸥接入）point-shop-sep

## 结构
##### point-shop/sep（跨事业群通兑 + 积分操作防腐层 + 兑鸥接入）[arch:point-shop-sep]

> 独立 monorepo，6 模块产出 3 个部署 app。[from:代码]

| 模块 | 说明 |
|------|------|
| 通兑平台 | 跨**事业群**积分清算：甲方（集团）↔ 乙方（事业群）按汇率换分、积分池出资、风控门控；自有清算流水，无 MQ |
| 积分操作防腐层 | 积分操作统一契约层，按策略路由到京豆/京东积分中台、CRM、万家、商羚等各后端；无状态 |
| 兑鸥接入 | 对外兑换提交入口，转发到通兑平台 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#point-shop/sep（跨事业群通兑 + 积分操作防腐层 + 兑鸥接入）[arch:point-shop-sep]` |
