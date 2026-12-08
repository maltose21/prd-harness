---
schema_version: 1
id: FINANCE-RULE-032
type: business-rule
title: 「积分余额」必须区分两层，不可混为一谈
domain: finance
tags:
- 跨模块
- 「积分余额」必须区分两层，不可混为一谈
- XM
- '7'
- 积分余额
- 必须区分两层
- 不可混为一谈
- 新增
summary: XM-7 「积分余额」必须区分两层，不可混为一谈 新增 ：凡 PRD 涉及「积分/京豆余额」的读写，第一步先判断属于下面哪一层——两层是不同账户、不同权威源、不同一致性模型。[from:代码] 层 是什么 权威源 一致性 谁维护
  ---- -------- -------- -------- -------- C 端…
confidence: tentative
source_refs:
- domains/finance/knowledge/cross-module-rules.md#cross-module-rules
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-XM-7
  legacy_type: cross_module
  legacy_path: domains/finance/knowledge/cross-module-rules.md
  legacy_line: 76
  legacy_end_line: 91
  last_verified_basis: legacy_index_generated_at
  rule_type: cross_module
  trigger: cross-module-rules
  conclusion: XM-7 「积分余额」必须区分两层，不可混为一谈 新增 ：凡 PRD 涉及「积分/京豆余额」的读写，第一步先判断属于下面哪一层——两层是不同账户、不同权威源、不同一致性模型。[from:代码] 层 是什么 权威源 一致性
    谁维护 ---- -------- -------- -------- -------- C 端…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 「积分余额」必须区分两层，不可混为一谈

## 定义
XM-7 「积分余额」必须区分两层，不可混为一谈 新增 ：凡 PRD 涉及「积分/京豆余额」的读写，第一步先判断属于下面哪一层——两层是不同账户、不同权威源、不同一致性模型。[from:代码] 层 是什么 权威源 一致性 谁维护 ---- -------- -------- -------- -------- C 端…

## 结构
##### XM-7 「积分余额」必须区分两层，不可混为一谈
**新增**：凡 PRD 涉及「积分/京豆余额」的读写，第一步先判断属于下面哪一层——两层是不同账户、不同权威源、不同一致性模型。[from:代码]

| 层 | 是什么 | 权威源 | 一致性 | 谁维护 |
|----|--------|--------|--------|--------|
| **C 端用户京豆余额** | 用户个人账户里的京豆（普通豆 + 按年份分槽营销豆）| 京豆余额账本 [arch:jingbean-core]（经门面 [arch:jifen-soa] 操作）| 强一致（扣减用乐观锁防超扣）| 京豆中台 |
| **业务方发豆预算池** | 业务方为发豆活动预存的额度 | 预算池账户（京豆运营侧维护）[arch:multi] | **最终一致（非强一致）**、只减不加、无充值入口、异步对账 | 京豆运营侧 |

- 兑换扣的是**C 端用户京豆余额**；发豆活动消耗的是**业务方发豆预算池**——两者不要互相套用余额校验/扣减逻辑。[from:代码]
- 预算池只减不加、异步跑批对账，因此「预算是否充足」的判断有延迟，PRD 涉及发豆额度控制时需考虑最终一致带来的临界透支风险。⚠️ [需确认:研发]
- 与 glossary「业务方发豆预算池 vs C 端用户余额」「京豆余额账本」「京豆对外门面」词条同源。

---

#### 三、跨模块共享概念一致性

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/cross-module-rules.md#cross-module-rules` |
