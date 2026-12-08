---
schema_version: 1
id: RECHARGE-RULE-003
type: business-rule
title: recharge · 3. 接口出参（SubmitRecharge…
domain: recharge
tags:
- '3.'
- 接口出参
- SubmitRechargeResultVo
- recharge
- recharge:3. 接口出参（SubmitRechargeResultVo）
summary: 3. 接口出参（SubmitRechargeResultVo） [core:代码分析 SubmitRechargeResultVo.java] 字段 业务含义 备注 ------ --------- ------ subCode
  / subMsg 子返回码 / 子返回消息 来源于预占/下单底层返回码 jdOrderI…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#3. 接口出参（SubmitRechargeResultVo）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:3. 接口出参（SubmitRechargeResultVo）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 85
  legacy_end_line: 102
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 3. 接口出参（SubmitRechargeResultVo）
  conclusion: 3. 接口出参（SubmitRechargeResultVo） [core:代码分析 SubmitRechargeResultVo.java] 字段 业务含义 备注 ------ --------- ------ subCode
    / subMsg 子返回码 / 子返回消息 来源于预占/下单底层返回码 jdOrderI…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 3. 接口出参（SubmitRecharge…

## 定义
3. 接口出参（SubmitRechargeResultVo） [core:代码分析 SubmitRechargeResultVo.java] 字段 业务含义 备注 ------ --------- ------ subCode / subMsg 子返回码 / 子返回消息 来源于预占/下单底层返回码 jdOrderI…

## 结构
#### 3. 接口出参（SubmitRechargeResultVo）

`[core:代码分析 SubmitRechargeResultVo.java]`

| 字段 | 业务含义 | 备注 |
|------|---------|------|
| subCode / subMsg | 子返回码 / 子返回消息 | 来源于预占/下单底层返回码 |
| jdOrderId | 京东订单号 | 关联京东订单 |
| thirdOrderId | 第三方订单号 | 关联第三方系统订单 |
| validateUrl | 实名认证链接 | 礼品卡：cpin与bpin不同、success=false、code=13/16 |
| operateRealNameUrl | 操作人实名链接 | 礼品卡：success=false、code=14 |
| payUrl | 支付链接 | 用户完成支付，本金≤0或屏蔽标时不返回 |

结果状态码映射规则（终态判定）`[core:代码分析 SubmitGiftCardRechargeStrategy.java buildResultDB/buildResult 269-301]`：
- 订单状态 ∈ `ORDER_FAIL_STATUS` → finish=false、code=FAIL
- 订单状态 ∈ `ORDER_SUCCESS_STATUS` → finish=true、code=SUCCESS
- 其余中间态 → finish=true、code=ACCEPTED（受理中，触发后续异步重试）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#3. 接口出参（SubmitRechargeResultVo）` |
