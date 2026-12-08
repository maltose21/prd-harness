---
schema_version: 1
id: FINANCE-RULE-539
type: business-rule
title: prd-process-rules-domain · 二、积分商城…
domain: finance
tags:
- prd-process-rules-domain
- 二、积分商城模块清单（对应通用 §三 模
- finance
- finance:prd-process-rules-domain.md#二、积分商城模块清单（对应通用 §三 模块聚焦）
summary: 二、积分商城模块清单（对应通用 §三 模块聚焦）
confidence: tentative
source_refs:
- domains/finance/knowledge/prd-process-rules-domain.md#二、积分商城模块清单（对应通用 §三 模块聚焦）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:prd-process-rules-domain.md#二、积分商城模块清单（对应通用 §三 模块聚焦）
  legacy_type: section
  legacy_path: domains/finance/knowledge/prd-process-rules-domain.md
  legacy_line: 19
  legacy_end_line: 31
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 二、积分商城模块清单（对应通用 §三 模块聚焦）
  conclusion: 二、积分商城模块清单（对应通用 §三 模块聚焦）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules-domain · 二、积分商城…

## 定义
二、积分商城模块清单（对应通用 §三 模块聚焦）

## 结构
#### 二、积分商城模块清单（对应通用 §三 模块聚焦）

- **兑换**（exchange）— 积分兑换商品的核心交易流程，见 `applications/exchange/knowledge/`
- **商品库存**（ware-stock）— 商品管理、SKU、库存分片与预占，见 `applications/ware-stock/knowledge/`
- **积分支付**（point-pay）— 积分扣减、回滚、混合支付、台账，见 `applications/point-pay/knowledge/`

涉及 jd-sep 和 fin-point-mall 交叉的技术约束时，需在模块聚焦阶段明确：
- 当前需求主要落在哪个仓库
- 是否涉及跨仓库调用（参考 `domains/finance/knowledge/architecture/cross-calls.md`）
- 迁移状态是否影响本次需求（参考 `domains/finance/knowledge/architecture/migration-status.md`）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/prd-process-rules-domain.md#二、积分商城模块清单（对应通用 §三 模块聚焦）` |
