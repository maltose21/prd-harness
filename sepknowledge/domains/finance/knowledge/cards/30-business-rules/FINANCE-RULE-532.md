---
schema_version: 1
id: FINANCE-RULE-532
type: business-rule
title: 拒绝"系统自动兜底"的诱惑，分清该由系统还是流程/校验保证
domain: finance
tags:
- 自动兜底
- 自动修正
- 强校验拦截
- SOP
- 反向场景
- finance
- finance-JDG-006
summary: 面对"让系统自动兜底/修正"的诉求，先想反向场景会不会自作主张；自动化要挡错，不要猜意图。
confidence: tentative
source_refs:
- domains/finance/knowledge/judgment-cards/finance-jdg-006.md#judgment-cards
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-24'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-JDG-006
  legacy_type: judgment
  legacy_path: domains/finance/knowledge/judgment-cards/finance-jdg-006.md
  legacy_line: 1
  legacy_end_line: 38
  last_verified_basis: legacy_last_verified
  rule_type: judgment
  trigger: judgment-cards
  conclusion: 面对"让系统自动兜底/修正"的诉求，先想反向场景会不会自作主张；自动化要挡错，不要猜意图。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 拒绝"系统自动兜底"的诱惑，分清该由系统还是流程/校验保证

## 定义
面对"让系统自动兜底/修正"的诉求，先想反向场景会不会自作主张；自动化要挡错，不要猜意图。

## 结构
---
schema_version: 1
id: finance-JDG-006
type: judgment
title: 拒绝"系统自动兜底"的诱惑，分清该由系统还是流程/校验保证
domain: finance
tags: [自动兜底, 自动修正, 强校验拦截, SOP, 反向场景]
summary: 面对"让系统自动兜底/修正"的诉求，先想反向场景会不会自作主张；自动化要挡错，不要猜意图。
confidence: pm_confirmed
source_refs: []
last_verified: 2026-06-24
related: []
---

### 判断卡：拒绝"系统自动兜底"的诱惑，分清该由系统还是流程/校验保证

> **覆盖判断**："让系统自动兜底/自动修正"类诉求该不该接——先压测反向场景，区分该系统挡错还是流程规范
> **来源**：BRD评审-生活服务包需求又来了！（2026-06-24，参与：王赫/邱语韬/邹晓佳/崔兆明）· 沉淀自 requirement-judgment-cases.md C6 迁移
> ⚠️ 快照可能落后当前代码，涉及关键改动前回源码复核

#### 原始诉求

曾因"类目下只有一个SKU、加白了SKU但没加白类目"导致线上报错，希望系统兜底——"SPU下只有一个SKU时，加白SKU自动等于加白类目"。

#### 判断依据（思考回放）

- 自动兜底听起来省事，先压测它的边界：上架时这条逻辑说得通，但下架场景会出问题——本来两个SKU下掉一个、只想下架不想动类目，系统却自动把整个类目加白了，引发新的非预期行为。
- 当多个操作叠加（下架+加白+只剩一个SKU），自动逻辑之间会相互影响，埋下更隐蔽的坑。
- 区分"这个问题该谁来保证"：根因是操作不当，更该用 SOP（操作顺序规范）+ 系统强校验（不满足条件直接拒绝创建、强提示去走SPU加白）来挡，而不是让系统自作主张去"猜"用户意图。
- 结论：不做自动兜底，改成强校验拦截 + SOP 双保险；同时认可"不能全靠人去记"，所以系统侧用"拦截"而非"自动修正"。

#### 能搬走的

面对"让系统自动兜底/自动修正"的诉求，先想它在反向场景（下架/回滚/叠加）会不会自作主张引发新问题；很多时候正确的不是"系统替用户做决定"，而是"系统拦住错误 + 流程规范保证"——自动化要挡错，不要猜意图。

#### 关联

- 案例库路由文件：`requirement-judgment-cases.md`

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/judgment-cards/finance-jdg-006.md#judgment-cards` |
