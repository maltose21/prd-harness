---
schema_version: 1
id: CARDPLATFORMCONSTITUTION-RULE-004
type: business-rule
title: card-platform-constitution · 数据模型…
domain: card-platform-constitution
tags:
- 数据模型原则
- card-platform-constitution
- card-platform-constitution:数据模型原则
summary: 数据模型原则 7. 余额=本金+赠金 — 对外返回的余额是本金+全部赠金的合计，分类明细作为附加字段返回。[来源:PM确认 PRD-2026-001 Round1] 8. 重复触发保护 — 所有写操作（充值/使用/回滚）重复触发时不得产生第二次资产变化或重复副作用；具体技术去重机制只作内部验证，不写入
  PRD。[来源…
confidence: tentative
source_refs:
- knowledge/domain/card-platform-constitution.md#数据模型原则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: card-platform-constitution:数据模型原则
  legacy_type: section
  legacy_path: domain/card-platform-constitution.md
  legacy_line: 23
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 数据模型原则
  conclusion: 数据模型原则 7. 余额=本金+赠金 — 对外返回的余额是本金+全部赠金的合计，分类明细作为附加字段返回。[来源:PM确认 PRD-2026-001 Round1] 8. 重复触发保护 — 所有写操作（充值/使用/回滚）重复触发时不得产生第二次资产变化或重复副作用；具体技术去重机制只作内部验证，不写入
    PRD。[来源…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# card-platform-constitution · 数据模型…

## 定义
数据模型原则 7. 余额=本金+赠金 — 对外返回的余额是本金+全部赠金的合计，分类明细作为附加字段返回。[来源:PM确认 PRD-2026-001 Round1] 8. 重复触发保护 — 所有写操作（充值/使用/回滚）重复触发时不得产生第二次资产变化或重复副作用；具体技术去重机制只作内部验证，不写入 PRD。[来源…

## 结构
#### 数据模型原则

7. **余额=本金+赠金** — 对外返回的余额是本金+全部赠金的合计，分类明细作为附加字段返回。[来源:PM确认 PRD-2026-001 Round1]

8. **重复触发保护** — 所有写操作（充值/使用/回滚）重复触发时不得产生第二次资产变化或重复副作用；具体技术去重机制只作内部验证，不写入 PRD。[来源:代码分析 RequestIdempotentManager]

9. **充值状态机不可跳步** — 充值操作严格遵循状态机流转（INIT→预占→下单→对账→完成），不可跳过中间状态。[来源:代码分析 状态机]

10. **容灾双机房** — 外部系统调用统一配置主备双机房自动切换，不允许单点调用。[来源:代码分析 SimpleRetryProxyFactoryBean]

---

*最后更新: 2026-06-02 | 来源: PRD-2026-001 分析 session + 代码库分析*

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/card-platform-constitution.md#数据模型原则` |
