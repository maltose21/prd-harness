---
schema_version: 1
id: THINKINGFACTORS-RULE-019
type: business-rule
title: thinking-factors · 补偿类因子（第三遍新增——覆…
domain: thinking-factors
tags:
- 补偿类因子
- 第三遍新增——覆盖转赠
- 充值
- 膨胀金域
- thinking-factors
- thinking-factors:补偿类因子（第三遍新增——覆盖转赠/充值/膨胀金域）
summary: 补偿类因子（第三遍新增——覆盖转赠/充值/膨胀金域） 当 PRD 涉及"非原子的多步操作""多系统协同写操作""异步流程"时，逐项确认： 因子项 追问形式 不确认后果 --- -------- --------- -----------
  COMP1 补偿链路设计 每个中间失败点需要回滚/补偿哪些已执行步骤？补偿操作的…
confidence: tentative
source_refs:
- knowledge/domain/thinking-factors.md#补偿类因子（第三遍新增——覆盖转赠/充值/膨胀金域）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: thinking-factors:补偿类因子（第三遍新增——覆盖转赠/充值/膨胀金域）
  legacy_type: section
  legacy_path: domain/thinking-factors.md
  legacy_line: 462
  legacy_end_line: 471
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 补偿类因子（第三遍新增——覆盖转赠/充值/膨胀金域）
  conclusion: 补偿类因子（第三遍新增——覆盖转赠/充值/膨胀金域） 当 PRD 涉及"非原子的多步操作""多系统协同写操作""异步流程"时，逐项确认： 因子项 追问形式 不确认后果 --- -------- --------- -----------
    COMP1 补偿链路设计 每个中间失败点需要回滚/补偿哪些已执行步骤？补偿操作的…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 补偿类因子（第三遍新增——覆…

## 定义
补偿类因子（第三遍新增——覆盖转赠/充值/膨胀金域） 当 PRD 涉及"非原子的多步操作""多系统协同写操作""异步流程"时，逐项确认： 因子项 追问形式 不确认后果 --- -------- --------- ----------- COMP1 补偿链路设计 每个中间失败点需要回滚/补偿哪些已执行步骤？补偿操作的…

## 结构
#### 补偿类因子（第三遍新增——覆盖转赠/充值/膨胀金域）

当 PRD 涉及"非原子的多步操作""多系统协同写操作""异步流程"时，逐项确认：

| # | 因子项 | 追问形式 | 不确认后果 |
|---|--------|---------|-----------|
| COMP1 | 补偿链路设计 | 每个中间失败点需要回滚/补偿哪些已执行步骤？补偿操作的执行顺序？补偿操作本身失败怎么办（二次补偿？人工介入？）？ | 部分成功导致数据不一致 |
| COMP2 | 补偿时效 | 失败后多久触发补偿？是立即补偿还是异步延迟？补偿有超时限制吗？ | 用户长时间看到中间状态 |
| COMP3 | 补偿可见性 | 补偿过程中用户看到什么状态？"处理中"？"部分成功"？补偿完成后是否通知用户？ | 用户困惑为什么资产状态变了 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/thinking-factors.md#补偿类因子（第三遍新增——覆盖转赠/充值/膨胀金域）` |
