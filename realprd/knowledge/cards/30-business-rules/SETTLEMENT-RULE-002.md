---
schema_version: 1
id: SETTLEMENT-RULE-002
type: business-rule
title: settlement · 1. 对外接口入参出参
domain: settlement
tags:
- '1.'
- 对外接口入参出参
- settlement
- settlement:1. 对外接口入参出参
summary: 1. 对外接口入参出参 1.1 通用结构 - 所有对外服务继承 AbstractApiService ，统一入口 execute() ：先 checkParam() 参数校验 → 再 doBusiness() 业务执行；全程
  try/catch， 任何异常被捕获后返回失败结果，不向上抛 （ code=FAIL, fi…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#1. 对外接口入参出参
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:1. 对外接口入参出参
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 29
  legacy_end_line: 80
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 1. 对外接口入参出参
  conclusion: 1. 对外接口入参出参 1.1 通用结构 - 所有对外服务继承 AbstractApiService ，统一入口 execute() ：先 checkParam() 参数校验 → 再 doBusiness() 业务执行；全程
    try/catch， 任何异常被捕获后返回失败结果，不向上抛 （ code=FAIL, fi…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 1. 对外接口入参出参

## 定义
1. 对外接口入参出参 1.1 通用结构 - 所有对外服务继承 AbstractApiService ，统一入口 execute() ：先 checkParam() 参数校验 → 再 doBusiness() 业务执行；全程 try/catch， 任何异常被捕获后返回失败结果，不向上抛 （ code=FAIL, fi…

## 结构
#### 1. 对外接口入参出参

##### 1.1 通用结构

- 所有对外服务继承 `AbstractApiService`，统一入口 `execute()`：先 `checkParam()` 参数校验 → 再 `doBusiness()` 业务执行；全程 try/catch，**任何异常被捕获后返回失败结果，不向上抛**（`code=FAIL, finish=false, msg=异常信息`）。[core:代码分析 AbstractApiService.java execute L45-74]
- 所有出参继承 `VirtualCardBaseResult`，公共字段：`finish`（请求是否完成）、`code`（状态码）、`msg`（消息）、`error`（错误详情 ErrorVO）。[core:代码分析 VirtualCardBaseResult.java]
- **统一业务日志钩子（2026-11 新增）**：`AbstractApiService` 新增静态 BizLogger 与 `doBizLog(param,result)` 空钩子，`execute()` 的 finally 内统一调用；核销链路（单卡核销）覆写记录"混合结算用卡"场景业务日志（详见 §13）。[core:代码分析 2026-11 AbstractApiService.java L35-36,74,104-111]

##### 1.2 批量核销（最重要）

| 项 | 内容 |
|----|------|
| 入参 | `VirtualCardBatchUseParam`：`orderUseCards`(List)、`uniformBizInfo`(语言透传)、`originId`、`businessEnv.pin` |
| `orderUseCards` 单元 | `OrderUseCardVO`：`order`(OrderVO)、`useVirtualCards`(用卡详情:卡号/扣款总额/卡类型/卡密)、`products`(商品) |
| `OrderVO` 字段 | `orderId`、`orgId`、`totalAmount` |
| 出参 | `VirtualCardUseResult`：`finish`、`orderExtMap`(顺手充扩展)、`cardSubAssetInfoVoList`(赠金信息，供结算页回滚复用) |

参数校验：param、orderUseCards、每个 order 的 orderId/orgId/totalAmount、products、businessEnv.pin 均非空。[core:代码分析 BatchUseVirtualCardService.java checkParam L24-41]

##### 1.3 批量回滚

| 项 | 内容 |
|----|------|
| 入参 | `VirtualCardBatchRollbackParam`：`orders`(List<OrderVO>)、`uniformBizInfo`、`originId`、`businessEnv.pin` |
| 出参 | `VirtualCardRollbackResult`（继承 VirtualCardBaseResult） |
| 校验 | orders、每个 order 的 orderId/orgId/totalAmount、originId、businessEnv.pin 非空 |

[core:代码分析 BatchRollbackVirtualCardService.java checkParam L26-39; VirtualCardBatchRollbackParam.java]

##### 1.4 单卡核销

| 项 | 内容 |
|----|------|
| 入参 | `VirtualCardUseParam`：`useVirtualCards`、`products`、`orgId`、`totalAmount`(本金总额)、`subAssetTotalAmountForOrder`(赠金总额)、`monthlyCardUseVo`(月卡)、`rechargeStepInfoVos`(即买即用档位)、`extMap`、`businessEnv.pin` |
| 出参 | `VirtualCardUseResult`（同批量核销） |

校验：products、orgId、originId、businessEnv.pin、totalAmount 非空；`useVirtualCards` **非空集合**（2026-11 前仅拒 null、空集合可通过进业务分支，现空集合直接参数异常）；含月卡时强校验 `monthlyCardUseVo.useAmount`，月卡即买即用时强校验 `rechargeAmount`/`monthlyRechargeStepInfoVos[0].validityPeriodDays`；E卡即买即用强校验 `deductId` 非空。[core:代码分析 2026-11 UseVirtualCardService.java checkParam L44; UseGiftCardStrategy.java checkParam L116]

##### 1.5 选卡试算

入参 `VirtualCardSelectParam`：`selectVirtualCards`(每张需 key 非空)、`products`、`rechargeStepInfoVos`、月卡相关集合等。出参 `VirtualCardSelectResult`：`virtualCardResultMap`(按卡类型分楼层)、`rechargeResult`、`directRechargeResultVo`、`totalDiscountVo`(折扣汇总)、`monthlyDirectRechargeResultList`，2026-11 起新增 `extMap`（请求级扩展信息，见 §14）。[core:代码分析 SelectVirtualCardService.java checkParam L33-46; SelectGiftCardStrategy.java doBusiness; 2026-11 新增字段见 §14]

##### 1.6 查询可用卡

入参 `VirtualCardPageParam`：`queryType`(查询类型枚举)、`products`、`areas`、`isQueryCount`、`page`、`businessEnv.pin`。出参 `VirtualCardPageResult`：`virtualCardResultMap`(按卡类型分楼层)、`selectedGiftCardIdList`、`directRechargeResultVo`。[core:代码分析 QueryGiftCardStrategy.java checkParam L49-65]

- **沃尔玛场景强校验**：`queryType` 为正 3 或 10000（`QueryTypeEnum.QUERY_TYPE_POSITIVE_3`/`QUERY_TYPE_10000`）查沃尔玛卡时，必带 `cardListPageFirstTime`（进结算页次数），否则参数异常。[core:代码分析 QueryVirtualCardService.java checkParam L51]
- **E卡/沃尔玛合并展示**：查/选卡出参把 E卡(`E`)与沃尔玛(`WALMART`)合并为 `E_WALMART`/`E_Walmart`，**沃尔玛展示在前**（先 append 沃尔玛再 E卡），且沃尔玛的全局可用/不可用 sku 不并入 E卡；领货码 `COLLAR`、福利金 `FULI` 单独字段。E卡与沃尔玛卡不可同时选中。[core:代码分析 QueryVirtualCardService.java mergeEcardAndWalmartResult; SelectVirtualCardService.java handleVirtualCardSelectResult]
- **大促 E 卡（XCard）独立楼层（2026-11 新增）**：查卡新增 `queryType` 9/-9（所有可用/不可用大促卡分页）映射到 XCARD 楼层；选卡侧 E 卡品牌中 `subBrandType=3`（大促子品牌）且业务标含 `openXcardFloor` 时才分到 XCARD 楼层，否则仍归 E 楼层。详见 §15。[core:代码分析 2026-11 QueryGiftCardStrategy.java L374-377,869-877; SelectGiftCardStrategy.java L1838-1846]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#1. 对外接口入参出参` |
