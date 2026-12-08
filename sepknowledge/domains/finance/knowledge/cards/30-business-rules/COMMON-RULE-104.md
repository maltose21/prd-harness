---
schema_version: 1
id: COMMON-RULE-104
type: business-rule
title: thinking-patterns-framework
domain: common
tags:
- thinking-patterns-framework
- 产品思维模式框架
- 跨域通用
- 积分商城校准
- 来源
- 移植自卡中台
- 思维模式框架
- 份已上线
summary: 产品思维模式框架（跨域通用，积分商城校准） 来源：移植自卡中台 RealPRD 思维模式框架 v3（7 份已上线 PRD × 18 模式 × 7 元特征提炼）。 2026-06-22 已用 33 篇积分商城历史 PRD 训练校准
  ：M1-M17 模式定义/流水线/类型路由经验证领域通用且适用积分商城；强度评分已按积分…
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 1
  legacy_end_line: 8
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 产品思维模式框架（跨域通用，积分商城校准） 来源：移植自卡中台 RealPRD 思维模式框架 v3（7 份已上线 PRD × 18 模式 × 7 元特征提炼）。 2026-06-22 已用 33 篇积分商城历史 PRD
    训练校准 ：M1-M17 模式定义/流水线/类型路由经验证领域通用且适用积分商城；强度评分已按积分…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework

## 定义
产品思维模式框架（跨域通用，积分商城校准） 来源：移植自卡中台 RealPRD 思维模式框架 v3（7 份已上线 PRD × 18 模式 × 7 元特征提炼）。 2026-06-22 已用 33 篇积分商城历史 PRD 训练校准 ：M1-M17 模式定义/流水线/类型路由经验证领域通用且适用积分商城；强度评分已按积分…

## 结构
### 产品思维模式框架（跨域通用，积分商城校准）

> 来源：移植自卡中台 RealPRD 思维模式框架 v3（7 份已上线 PRD × 18 模式 × 7 元特征提炼）。
> **2026-06-22 已用 33 篇积分商城历史 PRD 训练校准**：M1-M17 模式定义/流水线/类型路由经验证领域通用且适用积分商城；强度评分已按积分商城真实分布调整（积分商城以状态流转/消费写/库存为主，决策类为辅，与卡中台相反）。库存(STK)/逆向(CN)/改单(AMEND)/转移(OW)等积分商城专属能力见 `domains/finance/knowledge/thinking-factors.md`。
> 用途：1) 评估已有 PRD 的思维完整性 2) 指导新 PRD 撰写时的思考框架

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#文件引言` |
