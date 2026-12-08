---
schema_version: 1
id: TRANSFERGIFT-RULE-002
type: business-rule
title: transfer-gift · 1. 对外接口：applyTran…
domain: transfer-gift
tags:
- '1.'
- 对外接口：applyTransferRecharge
- 链路
- A
- 入口
- transfer-gift
- transfer-gift:1. 对外接口：applyTransferRecharge（链路 A 入口）
summary: 1. 对外接口：applyTransferRecharge（链路 A 入口） 项目 内容 ------ ------ JSF 方法 applyTransferRecharge ，策略名 applyTransferRechargeStrategy
  Color 网关方法 applyTransferRechargeAPI…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#1. 对外接口：applyTransferRecharge（链路 A 入口）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:1. 对外接口：applyTransferRecharge（链路 A 入口）
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 23
  legacy_end_line: 76
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 1. 对外接口：applyTransferRecharge（链路 A 入口）
  conclusion: 1. 对外接口：applyTransferRecharge（链路 A 入口） 项目 内容 ------ ------ JSF 方法 applyTransferRecharge ，策略名 applyTransferRechargeStrategy
    Color 网关方法 applyTransferRechargeAPI…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 1. 对外接口：applyTran…

## 定义
1. 对外接口：applyTransferRecharge（链路 A 入口） 项目 内容 ------ ------ JSF 方法 applyTransferRecharge ，策略名 applyTransferRechargeStrategy Color 网关方法 applyTransferRechargeAPI…

## 结构
#### 1. 对外接口：applyTransferRecharge（链路 A 入口）

| 项目 | 内容 |
|------|------|
| JSF 方法 | `applyTransferRecharge`，策略名 `applyTransferRechargeStrategy` |
| Color 网关方法 | `applyTransferRechargeAPI`（从 Map 解析构建 `ApplyTransferRechargeParam`） |
| 入参 | `ApplyTransferRechargeParam` |
| 出参 | `Result<ApplyTransferRechargeResult>` |
| 委托链 | `ApplyTransferRechargeService.execute()` → 策略 `ApplyTransferRechargeStrategy.doBusiness()` |
| 降级开关 | `metaData.isApplyTransferRechargeSwitch()`（false 即降级，返回 `SYSTEM_DEGRADATION`） |

[core:代码分析 ApplyTransferRechargeService.java doBusiness/28-58 getMethodName/60-63]
[core:代码分析 ApplyTransferRechargeStrategy.java getStrategyName/449-452 degradation/454-457]
[core:代码分析 MethodConstants.java API_METHOD_APPLY_TRANSFER_RECHARGE_VIRTUAL_CARD/95]

##### 1.1 入参 ApplyTransferRechargeParam 字段

| 字段 | 类型 | 含义 | 校验 |
|------|------|------|------|
| preCheck | boolean | 是否仅预检查（true=只查可升级膨胀金不触发转卡；缺省 true） | — |
| pin | String | 用户 pin | 非空（必填） |
| requestId | String | 业务 uuid（防重键之一） | 非空（必填） |
| eid | String | 设备指纹 | 非预检查(`!preCheck`)时必填 |
| userAgreementParam | UserAgreementParam | 用户协议参数 | 若传，协议类型须为 `EXPANSION_2_SHOPPING_CARD`，且 agreementSource/pin 非空 |
| businessEnvVO | BusinessEnvVO | 业务环境（userIp 等），缺失时用本机 IP 补全 | — |
| uniformBizInfo | UniformBizInfo | 四要素 | — |
| activityType | String | 膨胀金品类（空=转移所有膨胀金）；非空须 ∈ `EXPANSION_TRANSFER_TYPE_LIST` | 受限枚举校验 |
| colorReqVo | ColorReqVo | color 网关请求信息 | — |
| extMap | Map | 扩展键值 | — |

[core:代码分析 ApplyTransferRechargeParam.java 全字段/15-150]
[core:代码分析 ApplyTransferRechargeStrategy.java checkParam/156-172]

##### 1.2 出参 ApplyTransferRechargeResult

出参为 `List<TransferRechargeInfoVO>`，每项一条转充值订单（业务语言：每条"待转资产→目标卡"的转赠记录）：

| 字段 | 含义 |
|------|------|
| targetMemberId | 目标卡品牌 Id（礼品卡侧） |
| rechargeActivityId | 转卡活动 Id（激励配置） |
| sourceAssetsId | 资产来源 Id（膨胀金侧） |
| principalAmount | 本金 |
| bonusAmount | 赠金 |
| status | 转充值当前状态（`RechargeOrderStatusEnum.code`） |
| sourceAssetActivityId | 资产来源活动 Id（膨胀金侧） |

submitRechargeOrderModels 为空时返回成功并附 msg "调用成功,不存在膨胀金可升级"。
[core:代码分析 ApplyTransferRechargeResult.java 16-24]
[core:代码分析 TransferRechargeInfoVO.java 全字段/11-101]
[core:代码分析 ApplyTransferRechargeStrategy.java buildTransferResult/323-344]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#1. 对外接口：applyTransferRecharge（链路 A 入口）` |
