---
schema_version: 1
id: TRANSFERGIFT-RULE-007
type: business-rule
title: transfer-gift · 6. 提交管线：CommonSub…
domain: transfer-gift
tags:
- '6.'
- 提交管线：CommonSubmitRechargeServiceImpl
- 转赠提交
- 链路
- B
- 第一段
- transfer-gift
- transfer-gift:6. 提交管线：CommonSubmitRechargeServiceImpl（转赠提交 / 链路 B 第一段）
summary: 6. 提交管线：CommonSubmitRechargeServiceImpl（转赠提交 / 链路 B 第一段） doSubmitRecharge 顺序执行 11 步，每步先 checkOptAvailable 判门禁（不支持/状态不允许则跳过）。对
  外卖卡转赠提交 ( MEAL CARD TRANSFER PRES…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#6. 提交管线：CommonSubmitRechargeServiceImpl（转赠提交 / 链路 B 第一段）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:6. 提交管线：CommonSubmitRechargeServiceImpl（转赠提交 / 链路 B 第一段）
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 258
  legacy_end_line: 293
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 6. 提交管线：CommonSubmitRechargeServiceImpl（转赠提交 / 链路 B 第一段）
  conclusion: 6. 提交管线：CommonSubmitRechargeServiceImpl（转赠提交 / 链路 B 第一段） doSubmitRecharge 顺序执行 11 步，每步先 checkOptAvailable 判门禁（不支持/状态不允许则跳过）。对
    外卖卡转赠提交 ( MEAL CARD TRANSFER PRES…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 6. 提交管线：CommonSub…

## 定义
6. 提交管线：CommonSubmitRechargeServiceImpl（转赠提交 / 链路 B 第一段） doSubmitRecharge 顺序执行 11 步，每步先 checkOptAvailable 判门禁（不支持/状态不允许则跳过）。对 外卖卡转赠提交 ( MEAL CARD TRANSFER PRES…

## 结构
#### 6. 提交管线：CommonSubmitRechargeServiceImpl（转赠提交 / 链路 B 第一段）

`doSubmitRecharge` 顺序执行 11 步，每步先 `checkOptAvailable` 判门禁（不支持/状态不允许则跳过）。对**外卖卡转赠提交**(`MEAL_CARD_TRANSFER_PRESENT_RECHARGE`)，因其 supportedOperateTypes 仅 {核销红包/冲正红包/下单/回滚本金}，**只有这 4 类步骤真正执行**，其余（冻结/预占/通知/取链接/取消预占/解冻）全部跳过。
[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitRecharge/126-181]

| 步 | 方法 | 操作类型 | 关键行为 |
|----|------|------|------|
| 锁 | tryLock | — | 分布式锁 `doSubmitRecharge-uuid-%s` 5s，抢不到即返回 |
| 0 | doFreezeAndReQuery | freeze | 冻结膨胀金 + 重查并更新本金/赠金/卡状态（转赠不执行） |
| 1.1 | doPreAllocate | preAllocate | 调激励 `deductRechargeActStock` 预占库存（转赠不执行） |
| 1.2 | **doCheckAndConsumeHongBao** | checkAndConsumeHongBao | 赠金>0 时调红包 `consumeHongBao` 核销红包；成功→`consumeHongBaoSuccess`，失败→`consumeHongBaoFail` |
| 2 | **doSubmitOrder** | order | 调礼品卡 `marketSubmitOrder` 提单；成功→`submitOrderSuccess`，失败→`submitOrderFail` |
| 3 | doSendUpdateMsg | sendUpdateMsg | 发激励预占更新 MQ（转赠不执行） |
| 4 | doGetPayUrl | getUrl | 取支付链接（转赠不执行；本金<=0 跳过） |
| 5 | doCancelPreAllocate | cancelPreAllocate | 异常时发取消预占 MQ（转赠不执行） |
| 7 | **doRollBackGiftCard** | rollbackGiftCard | 提单超时回滚本金，调 `giftCardPurchaseServiceRpc.rollbackBalance`；成功→`rollbackGiftCardSuccess`，失败→`rollbackGiftCardFail` |
| 6 | **doCorrectHongBao** | correctHongBao | 赠金>0 时调红包 `correctHongBao` 冲正；成功→`correctHongBaoSuccess`，失败→`correctHongBaoFail` |
| 8 | doUnfreeze | unfreeze | 解冻膨胀金（转赠不执行） |
| 9 | doBizLog | — | 业务日志 |

[core:代码分析 CommonSubmitRechargeServiceImpl.java doCheckAndConsumeHongBao/235-258 doSubmitOrder/584-601 doRollBackGiftCard/189-201 doCorrectHongBao/209-226]

##### 6.1 转赠提交的失败补偿（非对称回滚）

- 核销红包失败 (`consumeHongBaoFail`) → 仅允许 `correctHongBao`（冲正红包）
- 下单失败 (`submitOrderFail`) → 允许 order 重试 / unfreeze / cancelPreAllocate / **correctHongBao**（红包已核销则需冲正）
- 回滚本金成功 (`rollbackGiftCardSuccess`) → 仍需 `correctHongBao`（先回本金再冲正红包）
[core:代码分析 RechargeOrderStatusEnum.java consumeHongBaoFail/42-43 submitOrderFail/49-53 rollbackGiftCardSuccess/69-70]

##### 6.2 红包核销参数构建（转赠载体细节）

`buildHongBaoDTOList`：从 `rechargePriceInfoParam.transferSubPropertyDetailVOS` 逐条取红包，仅 `discountAmount>0` 的纳入；填 pin/红包 id(cardNumber)/余额/核销金额/卡品牌 id(targetMemberId)/体系(orgFlag，按 cardType 经 `SubPropertyTypeEnum` 推出)。下单时转赠走 `buildStorageRuleDtosWithTransferDetails`：ruleType=`BONUS_HONG_BAO_GROUP`(1)，`giftCardPromotionFlag=GIFT_CARD_PROMOTION_FLAG_FOR_TRANSFER`(2)，`targetType=TARGET_TYPE_TO_ORTHER`(1，赠予他人)。
[core:代码分析 CommonSubmitRechargeServiceImpl.java buildHongBaoConsumeParamDTO/267-282 buildHongBaoDTOList/291-318 buildStorageRuleDtosWithTransferDetails/834-841]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#6. 提交管线：CommonSubmitRechargeServiceImpl（转赠提交 / 链路 B 第一段）` |
