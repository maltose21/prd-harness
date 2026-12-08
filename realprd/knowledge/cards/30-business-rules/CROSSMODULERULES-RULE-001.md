---
schema_version: 1
id: CROSSMODULERULES-RULE-001
type: business-rule
title: cross-module-rules · 模块间数据流总览
domain: cross-module-rules
tags:
- 模块间数据流总览
- cross-module-rules
- cross-module-rules:模块间数据流总览
summary: 模块间数据流总览 数据流 流向 传递数据 触发条件 --- -------- ------ --------- --------- 1 推荐域→充值域 推荐档位触发充值 充值金额+赠金+活动ID+活动类型 用户提单选中推荐档位
  2 推荐域→饭卡域 饭卡推档位 代我充/月卡档位 饭卡即买即用场景 3 结算域→充值域 即…
confidence: tentative
source_refs:
- knowledge/domain/cross-module-rules.md#模块间数据流总览
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: cross-module-rules:模块间数据流总览
  legacy_type: section
  legacy_path: domain/cross-module-rules.md
  legacy_line: 8
  legacy_end_line: 20
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 模块间数据流总览
  conclusion: 模块间数据流总览 数据流 流向 传递数据 触发条件 --- -------- ------ --------- --------- 1 推荐域→充值域 推荐档位触发充值 充值金额+赠金+活动ID+活动类型 用户提单选中推荐档位
    2 推荐域→饭卡域 饭卡推档位 代我充/月卡档位 饭卡即买即用场景 3 结算域→充值域 即…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# cross-module-rules · 模块间数据流总览

## 定义
模块间数据流总览 数据流 流向 传递数据 触发条件 --- -------- ------ --------- --------- 1 推荐域→充值域 推荐档位触发充值 充值金额+赠金+活动ID+活动类型 用户提单选中推荐档位 2 推荐域→饭卡域 饭卡推档位 代我充/月卡档位 饭卡即买即用场景 3 结算域→充值域 即…

## 结构
#### 模块间数据流总览

| # | 数据流 | 流向 | 传递数据 | 触发条件 |
|---|--------|------|---------|---------|
| 1 | 推荐域→充值域 | 推荐档位触发充值 | 充值金额+赠金+活动ID+活动类型 | 用户提单选中推荐档位 |
| 2 | 推荐域→饭卡域 | 饭卡推档位 | 代我充/月卡档位 | 饭卡即买即用场景 |
| 3 | 结算域→充值域 | 即买即用提单 | 选中卡MID+档位+订单金额 | 用户提单 |
| 4 | 饭卡域→充值域 | 月卡触发充值 | 代我充充值参数 | 月卡次数扣减后余额不足 |

**重要**：结算域回滚和充值域回滚是两个独立路径。逆向退款走聚宝盆，不经过卡中台。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/cross-module-rules.md#模块间数据流总览` |
