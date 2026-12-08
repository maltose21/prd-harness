---
schema_version: 1
id: MYCARDS-RULE-001
type: business-rule
title: my-cards · 一、JSF 对外接口层
domain: my-cards
tags:
- 一
- JSF
- 对外接口层
- my-cards
- my-cards:一、JSF 对外接口层
summary: 一、JSF 对外接口层 接口类： MyVirtualCardService （export 包）；实现类： MyVirtualCardServiceImpl （ @Service("myVirtualCardServiceImpl")
  ） 方法 入参 出参 用途 溯源 ------ ------ ------ ---…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#一、JSF 对外接口层
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:一、JSF 对外接口层
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 10
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一、JSF 对外接口层
  conclusion: 一、JSF 对外接口层 接口类： MyVirtualCardService （export 包）；实现类： MyVirtualCardServiceImpl （ @Service("myVirtualCardServiceImpl")
    ） 方法 入参 出参 用途 溯源 ------ ------ ------ ---…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 一、JSF 对外接口层

## 定义
一、JSF 对外接口层 接口类： MyVirtualCardService （export 包）；实现类： MyVirtualCardServiceImpl （ @Service("myVirtualCardServiceImpl") ） 方法 入参 出参 用途 溯源 ------ ------ ------ ---…

## 结构
#### 一、JSF 对外接口层

接口类：`MyVirtualCardService`（export 包）；实现类：`MyVirtualCardServiceImpl`（`@Service("myVirtualCardServiceImpl")`）

| 方法 | 入参 | 出参 | 用途 | 溯源 |
|------|------|------|------|------|
| queryVirtualCardBaseInfo | PropertyQueryGroupParam | Result<List<PropertyGroupVO>> | 卡汇总（各类型数量+总余额） | [core:代码分析 MyVirtualCardServiceImpl.java 95-108] |
| queryVirtualCardForPage | PropertyQueryListParam | PageResult<PropertyVO> | 卡列表分页 | [core:代码分析 MyVirtualCardServiceImpl.java 115-128] |
| queryPropertyDetailById | PropertyDetailQueryParam | Result<PropertyDetailResultVO> | 按卡查详情（余额+交易流水+扩展信息） | [core:代码分析 MyVirtualCardServiceImpl.java 154-165] |
| queryPropertyHistoryListForPage | PropertyQueryListParam | PageResult<PropertyVO> | 历史卡列表分页 | [core:代码分析 MyVirtualCardServiceImpl.java 172-183] |
| queryVirtualCardRechargeInfo | RechargeInfoGroupQueryParam | Result<List<RechargeInfoVo>> | 查充值档位（非本模块核心） | [core:代码分析 MyVirtualCardServiceImpl.java 136-147] |
| queryCardBalanceByVendor | VendorCardBalanceQueryParam | Result<List<PropertyVO>> | 按商家 ID 批量查卡余额（商家维度聚合，2026-07 新增） | [core:代码分析 MyVirtualCardServiceImpl.java 快照43de5317c] |
| queryRechargeInfoByVendor | RechargeInfoGroupQueryParam | Result<List<RechargeInfoVo>> | 按商家 ID 批量查充值活动+档位（2026-07 新增） | [core:代码分析 MyVirtualCardServiceImpl.java 快照43de5317c] |
| submitRecharge / applyTransferRecharge / queryRechargeOrder / queryRechargeOrderForType / queryUserAgreement / signAgreement | — | — | 充值/转充/协议（非本模块核心） | [core:代码分析 MyVirtualCardServiceImpl.java 186-260] |

> 按商家 ID（vendorId）批量查询是 2026-07 新增能力，主体逻辑（余额聚合三步 + 充值活动推荐选优 + 风控抹赠金）记于 shop-display 域 §17。本域仅登记其对外接口入口。

> 2026-11 出参 RechargeInfoVo 新增 touchstoneParamValue 字段（所属活动试金石实验标签值，旧活动允许为空），影响上表 queryVirtualCardRechargeInfo / queryRechargeInfoByVendor 两接口出参契约；字段级契约详见 shop-display §17 / recharge 域。[core:代码分析 2026-11 RechargeInfoVo.java 152-180 快照d64d594a]

**接口统一异常兜底**：每个方法体均为 try-catch 包裹，调用对应 ApiProcessService 的 `execute()`，正常返回结果并 `setUniformBizInfo`；异常时返回 `SYSTEM_EXCEPTION` 结果码、不抛出（保证查询接口不因单点异常崩溃）。[core:代码分析 MyVirtualCardServiceImpl.java 99-107, 119-126, 157-164]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#一、JSF 对外接口层` |
