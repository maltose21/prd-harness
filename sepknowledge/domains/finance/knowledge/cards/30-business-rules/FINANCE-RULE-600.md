---
schema_version: 1
id: FINANCE-RULE-600
type: business-rule
title: AUTH1 授权主体迁移（谁签发权限）
domain: finance
tags:
- AUTH1
- 授权主体迁移
- 谁签发权限
- 迁移后由哪个系统签发权限
- 积分商城是消费方还是签发方
- 老京麦权限是否保留过渡
- finance
- finance-factor-AUTH1
summary: 迁移后由哪个系统签发权限、积分商城是消费方还是签发方？老京麦权限是否保留过渡？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-AUTH1
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 85
  legacy_end_line: 85
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★
  conclusion: 迁移后由哪个系统签发权限、积分商城是消费方还是签发方？老京麦权限是否保留过渡？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# AUTH1 授权主体迁移（谁签发权限）

## 定义
迁移后由哪个系统签发权限、积分商城是消费方还是签发方？老京麦权限是否保留过渡？

## 结构
| AUTH1 | 授权主体迁移（谁签发权限）| 迁移后由哪个系统签发权限、积分商城是消费方还是签发方？老京麦权限是否保留过渡？ | 迁移后无人发权，运营全量打不开页面 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★` |
