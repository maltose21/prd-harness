---
schema_version: 1
id: RECHARGE-RULE-002
type: business-rule
title: recharge · 2. 接口入参（SubmitRecharge…
domain: recharge
tags:
- '2.'
- 接口入参
- SubmitRechargeParam
- 业务含义
- recharge
- recharge:2. 接口入参（SubmitRechargeParam，业务含义）
summary: 2. 接口入参（SubmitRechargeParam，业务含义） [core:代码分析 SubmitRechargeParam.java] 字段 业务含义 备注 ------ --------- ------ pin 用户标识
  必填，防重维度之一 uuid 请求维度防重标识 必填，幂等键之一；会拼接调用方 appN…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#2. 接口入参（SubmitRechargeParam，业务含义）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:2. 接口入参（SubmitRechargeParam，业务含义）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 44
  legacy_end_line: 84
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2. 接口入参（SubmitRechargeParam，业务含义）
  conclusion: 2. 接口入参（SubmitRechargeParam，业务含义） [core:代码分析 SubmitRechargeParam.java] 字段 业务含义 备注 ------ --------- ------ pin
    用户标识 必填，防重维度之一 uuid 请求维度防重标识 必填，幂等键之一；会拼接调用方 appN…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 2. 接口入参（SubmitRecharge…

## 定义
2. 接口入参（SubmitRechargeParam，业务含义） [core:代码分析 SubmitRechargeParam.java] 字段 业务含义 备注 ------ --------- ------ pin 用户标识 必填，防重维度之一 uuid 请求维度防重标识 必填，幂等键之一；会拼接调用方 appN…

## 结构
#### 2. 接口入参（SubmitRechargeParam，业务含义）

`[core:代码分析 SubmitRechargeParam.java]`

| 字段 | 业务含义 | 备注 |
|------|---------|------|
| pin | 用户标识 | 必填，防重维度之一 |
| uuid | 请求维度防重标识 | 必填，幂等键之一；会拼接调用方 appName |
| eid | 用户设备电子ID | 透传e卡使用 |
| memberId | 卡品牌id（时尚卡场景） | 非月卡类型必填（含转赠类型，BALANCE_TRANSFER 不豁免） |
| activityId | 活动ID | 除转赠类型外必填 |
| activityType | 活动类型 | 对应 RechargeActivityTypeEnum 的 code，路由核心字段 |
| businessEnvVO | 业务环境信息 | userIp 缺失时系统兜底取本机IP |
| rechargePriceInfoParam | 充值档位信息 | 见下表，核心入参 |
| rechargeSourceVo | 充值来源信息 | 时尚卡转卡(FASHION_TRANSFER)必填 |
| uniformBizInfo | 统一业务信息 | 透传激励/礼品卡 |
| extMap | 扩展信息 | 含支付链接屏蔽标、渠道、收银台开关等 |
| autoRechargeInfoVo | 周期充值信息 | 周期(自动)充值场景，含周期类型/时间 |
| acceptUserInfoVo | 收礼用户信息 | 送礼/转赠场景，含 newGiveGiftId/newReceiveGiftId |
| colorReqVo | color网关请求信息 | 风控/设备信息 |
| rechargeBizScene | 充值业务场景 | 整型字符串，透传激励 sceneTag/bizScene |
| userRightsInfo | 用户权益信息 | 透传 userRightsId |
| sendPayTagSet | sendPay 标签集合 | 透传礼品卡 |
| relatedGroupCardInfos | 聚合卡模式关联子卡信息 | 品牌饭卡mid路由用 |
| riskExtendMap | 风控透传 | 透传礼品卡 |

充值档位 RechargePriceInfoParam 关键字段 `[core:代码分析 RechargePriceInfoParam.java]`：

| 字段 | 业务含义 | 备注 |
|------|---------|------|
| rechargePriceId | 充值档位唯一标识 | 月卡场景必填 |
| rechargeAmount | 充值金额（本金） | ≤0 时不获取支付链接 |
| totalGiftAmount | 赠送金额（合计赠金） | >0 时校验赠金明细必填 |
| rechargeLimit | 充值限制次数 | 月卡场景必填 |
| orderGiftInfos | 赠金明细列表 | 决定是否预占、构建优惠规则 |
| rechargePriceType | 充值金额类型 | 1或null=固定本金，2=自定义本金 |
| transferSubPropertyDetailVOS | 转移子属性明细（转赠红包列表） | 转赠场景红包核销用 |
| creditRechargeFee | 信用充服务费 | 信用充场景必须>0 |
| skuId / validityPeriodDays / originalPrice / monthlyCardImg | 月卡 SKU / 有效期天数 / 原价 / 图片 | 月卡(MONTHLY_CARD_RECHARGE)场景必填 |
| hbStartTime / hbEndTime | 红包使用起止时间 | hbEndTime 作为优惠规则过期时间 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#2. 接口入参（SubmitRechargeParam，业务含义）` |
