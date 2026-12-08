---
schema_version: 1
id: FINANCE-RULE-553
type: business-rule
title: requirement-judgment-cases
domain: finance
tags:
- requirement-judgment-cases
- 需求判断案例库
- 从真实沟通记录积累
- 这篇是干什么的
- 拿到一个
- 新的
- 可能还很模糊
- 甚至自带方案
summary: 需求判断案例库（从真实沟通记录积累） 这篇是干什么的 ：拿到一个 新的、可能还很模糊、甚至自带方案 的 BRD/业务诉求时，照这里的案例去想——发现里面的问题，给出更靠谱的方案。 为什么是案例而不是清单 ：判断力靠类比真实案例迁移，不靠对一张抽象清单打勾。每个案例是一段"思考回放"——有人提了个什么诉求、当时怎么一步…
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-judgment-cases.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-judgment-cases.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-judgment-cases.md
  legacy_line: 1
  legacy_end_line: 14
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 需求判断案例库（从真实沟通记录积累） 这篇是干什么的 ：拿到一个 新的、可能还很模糊、甚至自带方案 的 BRD/业务诉求时，照这里的案例去想——发现里面的问题，给出更靠谱的方案。 为什么是案例而不是清单 ：判断力靠类比真实案例迁移，不靠对一张抽象清单打勾。每个案例是一段"思考回放"——有人提了个什么诉求、当时怎么一步…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-judgment-cases

## 定义
需求判断案例库（从真实沟通记录积累） 这篇是干什么的 ：拿到一个 新的、可能还很模糊、甚至自带方案 的 BRD/业务诉求时，照这里的案例去想——发现里面的问题，给出更靠谱的方案。 为什么是案例而不是清单 ：判断力靠类比真实案例迁移，不靠对一张抽象清单打勾。每个案例是一段"思考回放"——有人提了个什么诉求、当时怎么一步…

## 结构
### 需求判断案例库（从真实沟通记录积累）

> **这篇是干什么的**：拿到一个**新的、可能还很模糊、甚至自带方案**的 BRD/业务诉求时，照这里的案例去想——发现里面的问题，给出更靠谱的方案。
>
> **为什么是案例而不是清单**：判断力靠类比真实案例迁移，不靠对一张抽象清单打勾。每个案例是一段"思考回放"——有人提了个什么诉求、当时怎么一步步逼到真问题、最后给了什么方案。读的时候做的事是：**手上这个新诉求，像哪个案例？那段思路怎么搬过来？**
>
> **怎么生长**：PM 持续提供沟通记录/会议纪要，从中提炼新案例往下追加；旧判断被推翻就改那一段。**不编号成体系、不起方法论花名、不预设有几条**——怕的就是下一份纪要冒出新东西，框装不下。来源走 `/intake`（对话摄入）/ `/extract-thinking`（思维提炼）。
>
> **和其他 process 文件的关系**：这篇管**最上游的"判实质"**——这需求成不成立、落谁系统、底层模型支不支持、能拆出什么。判完之后：充分性检查交给 [[requirements-dimensions]]（现位于 `common/knowledge/requirements-dimensions.md`，必确认维度全不全），怎么拆交给 [[requirement-type-spines]]（本目录 `requirement-type-spines.md`，按类型选拆分轴）。三者串成需求处理链，这篇是入口。
>
> **边界**：这里只放"怎么想"。案例里涉及的**积分商城业务事实**（如某类积分的有效期规则、某条链路谁负责）属于业务知识，沉淀到 `domains/finance/knowledge/`（域）或 `applications/<module>/knowledge/`（单模块），本文件只引用、不复制。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-judgment-cases.md#文件引言` |
