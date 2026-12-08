---
schema_version: 1
id: TRANSFERGIFT-RULE-003
type: business-rule
title: transfer-gift · 2. 链路 A 主流程：Apply…
domain: transfer-gift
tags:
- '2.'
- 链路
- A
- 主流程：ApplyTransferRechargeStrategy.doBusiness
- transfer-gift
- transfer-gift:2. 链路 A 主流程：ApplyTransferRechargeStrategy.doBusiness
summary: '2. 链路 A 主流程：ApplyTransferRechargeStrategy.doBusiness 按顺序执行（预检查 preCheck=true 时跳过防重/协议/落库/异步提单，仅做查询）： 步 动作 说明 仅非预检查
  ---- ------ ------ :---: 0a 防重落库 checkTransa…'
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#2. 链路 A 主流程：ApplyTransferRechargeStrategy.doBusiness
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:2. 链路 A 主流程：ApplyTransferRechargeStrategy.doBusiness
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 77
  legacy_end_line: 119
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2. 链路 A 主流程：ApplyTransferRechargeStrategy.doBusiness
  conclusion: '2. 链路 A 主流程：ApplyTransferRechargeStrategy.doBusiness 按顺序执行（预检查 preCheck=true 时跳过防重/协议/落库/异步提单，仅做查询）： 步 动作 说明
    仅非预检查 ---- ------ ------ :---: 0a 防重落库 checkTransa…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 2. 链路 A 主流程：Apply…

## 定义
2. 链路 A 主流程：ApplyTransferRechargeStrategy.doBusiness 按顺序执行（预检查 preCheck=true 时跳过防重/协议/落库/异步提单，仅做查询）： 步 动作 说明 仅非预检查 ---- ------ ------ :---: 0a 防重落库 checkTransa…

## 结构
#### 2. 链路 A 主流程：ApplyTransferRechargeStrategy.doBusiness

按顺序执行（预检查 `preCheck=true` 时跳过防重/协议/落库/异步提单，仅做查询）：

| 步 | 动作 | 说明 | 仅非预检查 |
|----|------|------|:---:|
| 0a | 防重落库 `checkTransaction` | pin+uuid+bizScene 幂等表，详见 §3 | 是 |
| 0b | 协议落库 `checkUserAgreement` | 入参带协议则校验/落库；不带协议则校验用户是否已签 `EXPANSION_2_SHOPPING_CARD` 协议，未签返回 `INVALID` | 是 |
| 1 | 查膨胀金全量 `queryTransferExpansionList` | RPC `myExpansionMoneyServiceRpc.queryTransExpansionList`，分页查 CARD+ACTIVITY 两类资产 | — |
| 2 | 查膨胀金→礼品卡映射 `queryTransferMapperInfo` | RPC `myGiftCardServiceRpc.queryExpansionGiftCardMapperInfo`，1:n（按 memberId 分组） | — |
| 3 | 查激励可转活动 `queryRechargeActMap` | RPC `queryGiftCardRechargeInfo`/`queryGiftCardRechargeInfoV2`（开关 `isQueryRechargeInfoSwitchToV2`） | — |
| — | （2026-11）V2 查询失败语义加固 | V2 的 catch 由 Exception 改为 Throwable（Error 级失败也兜住）并补线程中断恢复；任何 Throwable 级失败统一降级为"无膨胀金可升级"成功返回，不向上抛（V1 仍 catch Exception）。失败仍返回 SYSTEM_RPC 不包装为成功，下游空 map 短路逻辑不变 | — |
| 4 | 初始化充值订单并批量落库 `initSubmitRechargeOrderModels` + `insertRechargeOrderModelBatch` | 绑定 assetId–memberId–activityId | 是 |
| — | 解除防重 `completeTransaction(COMPLETED)` | 落库后置完成 | 是 |
| — | 异步提单 | 每单 `asyncRechargeTaskExecutor.submit(doSubmitRecharge)` 走链路 B 提交管线 | 是 |
| 5 | 构造出参 `buildTransferResult` | — | — |

[core:代码分析 ApplyTransferRechargeStrategy.java doBusiness/174-216 insertRechargeOrderModelBatch/300-315]

> 2026-11 核查确认：V2 查询结果 DTO 同期新增试金石/动态档位字段（touchstoneParamValue 及档位级 5 字段），但链路 A 不设置 needQueryAlgorithmRechargeInfo、不消费这些新字段，转赠行为零变化；字段语义归充值推荐域 Core。此处留痕防未来误判。[core:代码分析 2026-11 MyGiftCardServiceRpcImpl.java 204, 237, 337-347 快照d64d594a；ApplyTransferRechargeStrategy.java 125-154]

##### 2.1 可转膨胀金过滤规则（硬条件，三者同时满足才可转）

[core:代码分析 ApplyTransferRechargeStrategy.java queryTransferExpansionList/436-442]

1. 冻结金额 `frozenAmount <= 0`（无冻结）
2. 本金 `totalBjAmount > 0`（本金为正）
3. 非受限资产 `!isLimitAssets()`

> 注：源码注释为"筛掉不可转的卡：冻结金额 > 0,本金 < 0,受限资产"。本金+赠金合计判断那行已被注释掉，当前只判本金 `totalBjAmount`。

##### 2.2 activityType 指定时的过滤

`queryRechargeActMap` 中：若入参 `activityType ∈ EXPANSION_TRANSFER_TYPE_LIST` 且与某 memberId 推出的活动类型不等，则跳过该 memberId（实现"指定品类膨胀金升级"）。
[core:代码分析 ApplyTransferRechargeStrategy.java queryRechargeActMap/391-394]

##### 2.3 requestId 追加 appName

`handleParam` 中，若 RPC 上下文有调用方 appName，则 `requestId = requestId + "-" + appName`（防重键按调用方隔离）。
[core:代码分析 ApplyTransferRechargeStrategy.java handleParam/232-236]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#2. 链路 A 主流程：ApplyTransferRechargeStrategy.doBusiness` |
