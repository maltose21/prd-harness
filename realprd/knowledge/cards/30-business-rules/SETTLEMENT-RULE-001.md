---
schema_version: 1
id: SETTLEMENT-RULE-001
type: business-rule
title: settlement · 0. 域职责与代码位置
domain: settlement
tags:
- '0.'
- 域职责与代码位置
- settlement
- settlement:0. 域职责与代码位置
summary: 0. 域职责与代码位置 结算核销域负责用户下单结算时对卡资产（本金）与赠金（红包）的 写操作 ：查询可用卡、选卡试算、核销（用卡）、回滚（冲正）。 能力 对外服务类 主策略类 ------ ----------- ---------
  查询可用卡（分页） QueryVirtualCardService QueryGif…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#0. 域职责与代码位置
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:0. 域职责与代码位置
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 9
  legacy_end_line: 28
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 0. 域职责与代码位置
  conclusion: 0. 域职责与代码位置 结算核销域负责用户下单结算时对卡资产（本金）与赠金（红包）的 写操作 ：查询可用卡、选卡试算、核销（用卡）、回滚（冲正）。 能力 对外服务类 主策略类 ------ ----------- ---------
    查询可用卡（分页） QueryVirtualCardService QueryGif…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 0. 域职责与代码位置

## 定义
0. 域职责与代码位置 结算核销域负责用户下单结算时对卡资产（本金）与赠金（红包）的 写操作 ：查询可用卡、选卡试算、核销（用卡）、回滚（冲正）。 能力 对外服务类 主策略类 ------ ----------- --------- 查询可用卡（分页） QueryVirtualCardService QueryGif…

## 结构
#### 0. 域职责与代码位置

结算核销域负责用户下单结算时对卡资产（本金）与赠金（红包）的**写操作**：查询可用卡、选卡试算、核销（用卡）、回滚（冲正）。

| 能力 | 对外服务类 | 主策略类 |
|------|-----------|---------|
| 查询可用卡（分页） | `QueryVirtualCardService` | `QueryGiftCardStrategy` |
| 选卡试算 | `SelectVirtualCardService` | `SelectGiftCardStrategy` |
| 单卡核销 | `UseVirtualCardService` | `UseGiftCardStrategy` |
| 批量核销 | `BatchUseVirtualCardService` | `BatchUseGiftCardStrategy` |
| 批量回滚 | `BatchRollbackVirtualCardService` | `BatchRollbackGiftCardStrategy` |
| 单卡回滚（适配层） | `RollbackCardServiceImpl`（旧接口入口） | `RollbackCardGCAServiceImpl`（赠金本金异步回滚真实落地处） |

代码路径：`virtual-card-sdk-service/.../integrate/service/api/`（对外服务）、`.../integrate/service/strategy/gift/`（礼品卡策略）。
[core:代码分析 目录结构 integrate/service/api, integrate/service/strategy/gift]

- **单卡回滚对外入口 `RollbackCardServiceImpl`（旧接口）**：入参 `RollBackVirtualCardParameter` 的可执行校验只保留 param、pin 非空；`virtualCardAmount/originId/orgId/giftCardType` 的非空校验已移除，`giftCardType=null` 默认路由 `giftCard`，再用 `getAdapterNameByType` → `{adapterName}_rollbackCardStrategy` 路由到 GCA 适配器。参数对象新增 `extMap` 并传入 `RollbackCardParam`；export 注释仍写 orgId 必填，与执行代码不一致，以可执行校验为准。校验移除不等于所有旧分支下游均可缺省这些值，缺失仍可能影响后续定位。批量回滚才走 `VirtualCardService.batchRollbackVirtualCard` 门面。[core:代码分析 2026-12 RollbackCardServiceImpl.java:22-51、RollBackVirtualCardParameter.java:20-27,58-62,169-174、RollbackCardGCAServiceImpl.java:111-116，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#0. 域职责与代码位置` |
