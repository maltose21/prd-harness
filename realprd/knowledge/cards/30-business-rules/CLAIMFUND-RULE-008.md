---
schema_version: 1
id: CLAIMFUND-RULE-008
type: business-rule
title: claim-fund · 7. 数据持久化与事务（ClaimFun…
domain: claim-fund
tags:
- '7.'
- 数据持久化与事务
- ClaimFundBizServiceImpl
- claim-fund
- claim-fund:7. 数据持久化与事务（ClaimFundBizServiceImpl）
summary: 7. 数据持久化与事务（ClaimFundBizServiceImpl） 方法 事务内操作 用途 ------ ----------- ------ create insert 主单 + insertBatch 订单 + insertBatch
  流程 创建认领单（三表一致） modify modify 主单 + mo…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#7. 数据持久化与事务（ClaimFundBizServiceImpl）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:7. 数据持久化与事务（ClaimFundBizServiceImpl）
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 243
  legacy_end_line: 266
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 7. 数据持久化与事务（ClaimFundBizServiceImpl）
  conclusion: 7. 数据持久化与事务（ClaimFundBizServiceImpl） 方法 事务内操作 用途 ------ ----------- ------ create insert 主单 + insertBatch 订单
    + insertBatch 流程 创建认领单（三表一致） modify modify 主单 + mo…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 7. 数据持久化与事务（ClaimFun…

## 定义
7. 数据持久化与事务（ClaimFundBizServiceImpl） 方法 事务内操作 用途 ------ ----------- ------ create insert 主单 + insertBatch 订单 + insertBatch 流程 创建认领单（三表一致） modify modify 主单 + mo…

## 结构
#### 7. 数据持久化与事务（ClaimFundBizServiceImpl）

| 方法 | 事务内操作 | 用途 |
|------|-----------|------|
| create | insert 主单 + insertBatch 订单 + insertBatch 流程 | 创建认领单（三表一致） |
| modify | modify 主单 + modify 流程 | 更新状态与 flowId |
| modifyByCheck | 仅 modify 流程（带 flowNode） | 推进流程节点 |
| modifyByOrderId | modify 主单 + modifyByOrderId 流程 | 按订单维度更新 |

[core:代码分析 ClaimFundBizServiceImpl.java 104-207, 740-772]
- 均用 `TransactionTemplate` 包裹；失败 `setRollbackOnly` 并抛 RuntimeException（不吞异常）。
- 分表索引由 `TableUtil.getTableIndexFull(pin)` 按 pin 计算。[ClaimFundBizServiceImpl.java 109]

##### createFlow — 调用 XBP 创建申请单
[core:代码分析 ClaimFundBizServiceImpl.java 426-447]
```
1. getClaimXbpConfig()：解析 metaData.getClaimXbpConfig()（DUCC）→ ClaimXbpConfigDTO，解析失败抛异常
2. CalimFundConvert.convertXbpParam(pin, model, config) 组装 XBP 参数
3. xbpClientRpc.createXbp(param) → 返回 ticketId
4. modify 回写认领单/流程上的 xbpId（flowId 从状态标记变为真实单号）
```

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#7. 数据持久化与事务（ClaimFundBizServiceImpl）` |
