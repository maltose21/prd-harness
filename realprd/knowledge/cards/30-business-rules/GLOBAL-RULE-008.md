---
schema_version: 1
id: GLOBAL-RULE-008
type: business-rule
title: global · 全局枚举补充（跨域引用）
domain: global
tags:
- 全局枚举补充
- 跨域引用
- global
- global:全局枚举补充（跨域引用）
summary: 全局枚举补充（跨域引用） 全局引用的枚举计数与索引，防"卡种/状态/活动类型不全"导致的链路遗漏。明细归各自领域文件，此处只留计数与关键语义。 - SubPropertyTypeEnum — 子资产类型，共 21 个取值 ，七元组字段：subTypeId、name、hongbaoOrg（红包体系英文名）、hongba…
confidence: tentative
source_refs:
- knowledge/core/global.md#全局枚举补充（跨域引用）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:全局枚举补充（跨域引用）
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 311
  legacy_end_line: 329
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 全局枚举补充（跨域引用）
  conclusion: 全局枚举补充（跨域引用） 全局引用的枚举计数与索引，防"卡种/状态/活动类型不全"导致的链路遗漏。明细归各自领域文件，此处只留计数与关键语义。 - SubPropertyTypeEnum — 子资产类型，共 21 个取值
    ，七元组字段：subTypeId、name、hongbaoOrg（红包体系英文名）、hongba…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 全局枚举补充（跨域引用）

## 定义
全局枚举补充（跨域引用） 全局引用的枚举计数与索引，防"卡种/状态/活动类型不全"导致的链路遗漏。明细归各自领域文件，此处只留计数与关键语义。 - SubPropertyTypeEnum — 子资产类型，共 21 个取值 ，七元组字段：subTypeId、name、hongbaoOrg（红包体系英文名）、hongba…

## 结构
#### 全局枚举补充（跨域引用）

> 全局引用的枚举计数与索引，防"卡种/状态/活动类型不全"导致的链路遗漏。明细归各自领域文件，此处只留计数与关键语义。

- **SubPropertyTypeEnum** — 子资产类型，共 **21 个取值**，七元组字段：subTypeId、name、hongbaoOrg（红包体系英文名）、hongbaoOrgFlag（红包体系64位标记）、bizType、cardType、isGiftCard。全量取值见上文「卡类型体系」表。[core:代码分析 SubPropertyTypeEnum.java]
- **RechargeActivityTypeEnum** — 充值活动类型，共 **42 个取值**（2026-11 由 41→42，新增 CASHBOX_MARKET_RECHARGE『小金库充超市卡』：positionCode=17, actCode=5, cardTypeCode=1, orderTypeCode=16, orderChannel="SUPER_MARKET_XJK", orderBusiness="7", cardType="1081", riskSceneType=1, businessType=7, 支持操作=预占/取消预占/下单/获取URL/发更新消息；ExportRechargeActivityTypeEnum 同步镜像；仓内除枚举定义外无其他 Java 引用，活动类型经配置/DUCC 路由），覆盖各卡种×充值形态：普通充值/送礼充值/转移充值/信用充值/膨胀金转充/退款赠卡/月卡充值等，多字段元组（positionCode 激励position、actCode 玩法类型、cardTypeCode、orderTypeCode 礼品卡RechargeType）。明细归 recharge 域 §10。[core:代码分析 RechargeActivityTypeEnum.java:310-316, ExportRechargeActivityTypeEnum.java:43 2026-11]
- **RechargeOrderStatusEnum** — 充值订单状态，共 **26 个取值**，每个带 nextOptSet（下一步可执行操作集）；终态含 RETRY_FINAL_DONE（重试到上限）、RECHARGE_ORDER_COMPLETE（履约完成）。明细归 recharge 域。[core:代码分析 RechargeOrderStatusEnum.java]
- **FundsTypeEnum** — 资金类型，共 **3 个取值**：本金购物卡("1"→SHOPPING_CARD)、赠金("2"→HONG_BAO)、UNKNOWN("-1")。区分「本金」与「赠金」两类资金。[core:代码分析 FundsTypeEnum.java]
- **CardResourceEnum** — 卡资源来源，共 2 个：LPK（礼品卡）、EXPANSION（膨胀金）。[core:代码分析 CardResourceEnum.java]
- **TransactionTypeEnum** — 交易类型，多组正逆向（本金类"1"、消费类"2"、赠金类），含外卖卡系列 101~212 正逆向 + 赠金到账/回收/过期系列，关联 FundsTypeEnum 区分本金/赠金。明细归对应域。[core:代码分析 TransactionTypeEnum.java]
- **TradeEntranceBizEnum** — 结算入口业务场景，共 2 个：JIN_LI（"50"，即买即用-企业锦鲤，需动态改 JSF 超时）、CARD_GROUP（"mealCardGroup"，外卖卡聚合）。[core:代码分析 TradeEntranceBizEnum.java]
- **ReceivedGiftTypeEnum** — 收礼类型：RECEIVE（10，收礼领取）、RETURN（20，收礼过期返还）。[core:代码分析 ReceivedGiftTypeEnum.java]
- **GiftMqBizEnum** — 礼赠 MQ 业务类型（外卖卡/外卖品牌卡 × 充赠/转赠 × 领取/退回）。[core:代码分析 GiftMqBizEnum.java]
- **QueryTypeEnum / GiftQueryTypeEnum** — 2026-11 新增 9/-9 两个查询类型：『所有可用/不可用大促卡分页』（adapters=[GIFT_CARD]，镜像枚举同路由 QueryGiftCardStrategy）。[core:代码分析 QueryTypeEnum.java:38-40, GiftQueryTypeEnum.java:28-30 2026-11]
- **VirtualCardResultEnum** — 2026-11 新增楼层码 XCARD("xcard","大促 E 卡")；配套 Constants.OPEN_XCARD_FLOOR="openXcardFloor" 楼层切量标：选卡分组时 E 卡族（brandType∈{0,1,2,5}）中 brandType=1 且 subBrandType=3 的卡，bizTags 含该标时归入 XCARD 楼层、不含时归 E 楼层（『卡的楼层归属仍为 XCARD』——卡自身楼层标与返回楼层是两层语义）。明细归 shop-display/settlement 域。[core:代码分析 VirtualCardResultEnum.java:20, Constants.java:355-360, SelectGiftCardStrategy.java:1838-1845 2026-11]
- **CrossGroupDedupRuleEnum** — 2026-11 新增：跨分堆同卡种择一规则 MIN/MAX/RANDOM（RANDOM 结果不可复现；配置字段注释只写 MIN/MAX 但值域以枚举为准）。归 recommendation 域。[core:代码分析 CrossGroupDedupRuleEnum.java:19-42 2026-11]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#全局枚举补充（跨域引用）` |
