---
schema_version: 1
id: RECHARGE-RULE-005
type: business-rule
title: recharge · 5. 充值下单主流程（CommonSubmi…
domain: recharge
tags:
- '5.'
- 充值下单主流程
- CommonSubmitRechargeServiceImpl.doSubmitRecharge
- recharge
- recharge:5. 充值下单主流程（CommonSubmitRechargeServiceImpl.doSubmitRecharge）
summary: 5. 充值下单主流程（CommonSubmitRechargeServiceImpl.doSubmitRecharge） 全流程串行 pipeline，每步前置 checkOptAvailable 门控（见第7节）。 [core:代码分析
  CommonSubmitRechargeServiceImpl.java do…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#5. 充值下单主流程（CommonSubmitRechargeServiceImpl.doSubmitRecharge）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:5. 充值下单主流程（CommonSubmitRechargeServiceImpl.doSubmitRecharge）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 122
  legacy_end_line: 146
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 5. 充值下单主流程（CommonSubmitRechargeServiceImpl.doSubmitRecharge）
  conclusion: 5. 充值下单主流程（CommonSubmitRechargeServiceImpl.doSubmitRecharge） 全流程串行 pipeline，每步前置 checkOptAvailable 门控（见第7节）。
    [core:代码分析 CommonSubmitRechargeServiceImpl.java do…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 5. 充值下单主流程（CommonSubmi…

## 定义
5. 充值下单主流程（CommonSubmitRechargeServiceImpl.doSubmitRecharge） 全流程串行 pipeline，每步前置 checkOptAvailable 门控（见第7节）。 [core:代码分析 CommonSubmitRechargeServiceImpl.java do…

## 结构
#### 5. 充值下单主流程（CommonSubmitRechargeServiceImpl.doSubmitRecharge）

全流程串行 pipeline，每步前置 `checkOptAvailable` 门控（见第7节）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitRecharge 126-181]`

执行顺序（代码注释序号）：
- **分布式锁**：`tryLock("doSubmitRecharge-uuid-%s", 5秒)`，抢锁失败直接返回空结果（"充值单已在执行"）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitRecharge 131-137]`
- **0 冻结+二次查询**（doFreezeAndReQuery）：调膨胀金冻结原卡；成功→FREEZE_SUCCESS 并二次查询实时本金(totalBjAmount)/赠金(totalPzjAmount)更新模型；失败→FREEZE_FAIL 并 return。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doFreezeAndReQuery 422-442]`
- **1.1 预占**（doPreAllocate）：生成预占单号 `getGiftDeductId(pin,uuid)`，调激励 `deductRechargeActStock`；成功→PRE_ALLOCATE_SUCCESS（回写真实 deductId、actEnvProfiles），失败→PRE_ALLOCATE_FAIL。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doPreAllocate 534-564]`
- **1.2 红包校验核销**（doCheckAndConsumeHongBao）：仅 bonusAmount>0 执行，调红包核销；成功→CONSUME_HONGBAO_SUCCESS(subCode=0)，失败→CONSUME_HONGBAO_FAIL(subCode=4001)。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doCheckAndConsumeHongBao 235-258]`
- **2 提单**（doSubmitOrder）：调礼品卡 `marketSubmitOrder`；成功→记录 jdOrderId、SUBMIT_ORDER_SUCCESS，失败→SUBMIT_ORDER_FAIL。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitOrder 584-601]`
- **3 通知激励下单完成**（doSendUpdateMsg）：满足预占条件时发 MQ（preAllocateUpdateMqProducer）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doSendUpdateMsg 351-370]`
- **4 获取支付链接**（doGetPayUrl）：extMap 含 BLOCK_PAY_URL_MARK=true 或本金≤0 时跳过；否则调礼品卡 `getPayUrl` 写入 payUrl。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doGetPayUrl 621-637]`
- **5 取消预占**（doCancelPreAllocate，异常补偿）：满足条件发取消 MQ（reserveCancelMqProducer）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doCancelPreAllocate 471-486]`
- **7 回滚本金**（doRollBackGiftCard，异常补偿，仅提单超时调用）：调礼品卡 `rollbackBalance`；成功→ROLLBACK_GIFTCARD_SUCCESS，失败→ROLLBACK_GIFTCARD_FAIL。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doRollBackGiftCard 189-201]`
- **6 冲正红包**（doCorrectHongBao，异常补偿）：bonusAmount>0 时调红包冲正；成功→CORRECT_HONGBAO_SUCCESS，失败→CORRECT_HONGBAO_FAIL。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doCorrectHongBao 209-226]`
- **8 解冻**（doUnfreeze，异常补偿）：调膨胀金解冻原卡（freezeOpt=false）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doUnfreeze 321-333]`
- **9 业务日志**（doBizLog）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doBizLog 339-343]`

是否需要预占判定 `checkNeedPreAllocate`：orderGiftInfos 为空→false；存在有效赠品（type非空，且若为红包类型则金额>0）→true。`[core:代码分析 CommonSubmitRechargeServiceImpl.java checkNeedPreAllocate/checkGiftInfo 566-576/877-886]`

激励预占入参关键字段（位置/玩法编码）`[core:代码分析 CommonSubmitRechargeServiceImpl.java buildRechargeDeductionRequestDto 672-705]`：
- position：1=超市卡频道，2=通天塔，3=顺手充，4=退款转超市卡，5=时尚充值返卡，6=时尚转卡
- actType：玩法类型（17=时尚充值返）
- certificateId：品牌饭卡信用充传 activityBindingMemberId（活动绑定卡），否则传 targetMemberId

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#5. 充值下单主流程（CommonSubmitRechargeServiceImpl.doSubmitRecharge）` |
