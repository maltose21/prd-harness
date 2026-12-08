---
schema_version: 1
id: TRANSFERGIFT-RULE-009
type: business-rule
title: transfer-gift · 8. 红包作为转赠载体的机制
domain: transfer-gift
tags:
- '8.'
- 红包作为转赠载体的机制
- transfer-gift
- transfer-gift:8. 红包作为转赠载体的机制
summary: 8. 红包作为转赠载体的机制 转赠的"赠金"以红包(HongBao)承载，全程经红包系统三类操作： 业务动作 适配层方法 底层红包服务 成功码 --------- ----------- ------ ------ 核销红包（提交时扣减）
  HongBaoConsumeServiceRpcImpl.consumeHon…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#8. 红包作为转赠载体的机制
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:8. 红包作为转赠载体的机制
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 326
  legacy_end_line: 358
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 8. 红包作为转赠载体的机制
  conclusion: 8. 红包作为转赠载体的机制 转赠的"赠金"以红包(HongBao)承载，全程经红包系统三类操作： 业务动作 适配层方法 底层红包服务 成功码 --------- ----------- ------ ------
    核销红包（提交时扣减） HongBaoConsumeServiceRpcImpl.consumeHon…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 8. 红包作为转赠载体的机制

## 定义
8. 红包作为转赠载体的机制 转赠的"赠金"以红包(HongBao)承载，全程经红包系统三类操作： 业务动作 适配层方法 底层红包服务 成功码 --------- ----------- ------ ------ 核销红包（提交时扣减） HongBaoConsumeServiceRpcImpl.consumeHon…

## 结构
#### 8. 红包作为转赠载体的机制

转赠的"赠金"以红包(HongBao)承载，全程经红包系统三类操作：

| 业务动作 | 适配层方法 | 底层红包服务 | 成功码 |
|---------|-----------|------|------|
| 核销红包（提交时扣减） | `HongBaoConsumeServiceRpcImpl.consumeHongBao` | `HongBaoConsumeService.consumeHongBao` | `HONG_BAO_SUCCESS_CODE=200` |
| 冲正红包（失败回滚） | `HongBaoConsumeServiceRpcImpl.correctHongBao` | `HongBaoConsumeService.correctHongBao` | 200 或 `HONG_BAO_CORRECT_SUCCESS_CODE=301` |
| 红包转移（履约时转给收礼人） | `IHongBaoSendServiceRpc.transferHongBao` | `HongBaoSendService.transferHongBao` | `Constants.HONG_BAO_SUCCESS_CODE` |

[core:代码分析 HongBaoConsumeServiceRpcImpl.java consumeHongBao/142-171 correctHongBao/239-268]
[core:代码分析 IHongBaoSendServiceRpc.java transferHongBao/14-20]
[core:代码分析 Constants.java HONG_BAO_SUCCESS_CODE/153 HONG_BAO_CORRECT_SUCCESS_CODE/155]

##### 8.1 核销/冲正入参固定项

- 核销类型 `CONSUME_TYPE=3`（红包维度）；红包标记 `HB_FLAG="0"`（现金已下线，固定 0）
- 扩展 `TRANSFER_HONG_BAO_SCENE="1"`
- 体系 `orgFlag`、标记 `hbFlag` 由调用方不传、适配层填默认值（"转赠只能固定外卖卡"）
[core:代码分析 HongBaoConsumeServiceRpcImpl.java CONSUME_TYPE/51 HB_FLAG/56 buildHongBaoConsumeParam/179-191 transfer/217-236]

##### 8.2 红包转移入参（HongBaoConverter.convert）

履约时构建 `HongBaoTransferParamDto`：sendPin=送礼人(rechargePin)、receivePin=收礼人、receiveOrderNo=收礼订单号、sendOrderNo=送礼订单号、uuid=preAllocateId、consumeUuid=newGiveGiftId；逐条转 `transferSubPropertyDetailVOS`（`fundType==1` 跳过，只转红包类）填红包 id+余额(取 discountAmount)。
[core:代码分析 HongBaoConverter.java convert/82-108]

##### 8.3 HongBaoGiveCashHelper（红包抵扣顺序填充）

辅助 helper，向红包/子资产的 `extJson` 写入抵扣顺序 `card_discountOrder`（红包覆盖写、子资产不覆盖）。仅做展示/抵扣排序填充，不参与转赠状态流转。
[core:代码分析 HongBaoGiveCashHelper.java fillHongBaoTradeMarketingSelectResult/26-30 fillSubAssetListDiscount/39-51 putJsonValue/53-80]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#8. 红包作为转赠载体的机制` |
