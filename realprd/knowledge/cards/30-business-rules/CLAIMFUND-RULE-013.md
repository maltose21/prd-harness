---
schema_version: 1
id: CLAIMFUND-RULE-013
type: business-rule
title: claim-fund · 13. 配置开关（DUCC / Laf）
domain: claim-fund
tags:
- '13.'
- 配置开关
- DUCC
- Laf
- claim-fund
- claim-fund:13. 配置开关（DUCC / Laf）
summary: 13. 配置开关（DUCC / Laf） 配置项 来源 作用 -------- ------ ------ metaData.isXbpAgentOn() MetaData Agent 智能预审总开关， 默认 false ；决定初始
  flowId 走 NEED CALL 还是 XBP WAITING（默认 false…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#13. 配置开关（DUCC / Laf）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:13. 配置开关（DUCC / Laf）
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 452
  legacy_end_line: 467
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 13. 配置开关（DUCC / Laf）
  conclusion: 13. 配置开关（DUCC / Laf） 配置项 来源 作用 -------- ------ ------ metaData.isXbpAgentOn() MetaData Agent 智能预审总开关， 默认 false
    ；决定初始 flowId 走 NEED CALL 还是 XBP WAITING（默认 false…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 13. 配置开关（DUCC / Laf）

## 定义
13. 配置开关（DUCC / Laf） 配置项 来源 作用 -------- ------ ------ metaData.isXbpAgentOn() MetaData Agent 智能预审总开关， 默认 false ；决定初始 flowId 走 NEED CALL 还是 XBP WAITING（默认 false…

## 结构
#### 13. 配置开关（DUCC / Laf）

| 配置项 | 来源 | 作用 |
|--------|------|------|
| metaData.isXbpAgentOn() | MetaData | Agent 智能预审总开关，**默认 false**；决定初始 flowId 走 NEED_CALL 还是 XBP_WAITING（默认 false 时直接 XBP_WAITING、初始flowId=0） |
| metaData.isClaimFundRetryOn() | @LafValue("claimFundRetryOn")，**默认 true** | 同时管控 `ClaimFundFlowRetryJob` 与 `ClaimFundRetryCountJob`；关闭后停"补建XBP"与"积压报警"两个任务（直接return） |
| metaData.getAgentConfigSet() | MetaData | Agent 配置集（token/erp/agentId/workFlowId/轮询参数，maxPollingTime 默认10000/pollingInterval 默认1000）；空则跳过 Agent |
| metaData.getClaimXbpConfig() | MetaData | XBP 单模板配置（ClaimXbpConfigDTO） |
| metaData.getMarkEnv() | MetaData | 环境标记，flowId 加前缀实现预发/线上隔离 |
| xbpConfig | @LafValue("xbpConfig") | XBP 连接配置（apiUser/apiSign/env） |
| ${table.nums} | @Value | 分表数量，扫描任务遍历范围 |

[core:代码分析 ClaimFundBizServiceImpl.java 88-101,438-447,600 / XbpClientRpcImpl.java 43-44 / ClaimFundHelper.java 17-21]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#13. 配置开关（DUCC / Laf）` |
