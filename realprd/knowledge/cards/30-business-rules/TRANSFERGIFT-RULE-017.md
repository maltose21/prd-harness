---
schema_version: 1
id: TRANSFERGIFT-RULE-017
type: business-rule
title: transfer-gift · 需求分析必确认维度
domain: transfer-gift
tags:
- 需求分析必确认维度
- transfer-gift
- transfer-gift:需求分析必确认维度
summary: 需求分析必确认维度 任何涉及转赠域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。 如果 BRD 未提及某维度，生成 [产品] 追问。 维度 可选值 判断依据 不确认的后果 --- ------ --------
  --------- ------------- TD1 卡类型 外卖卡 / 外卖品牌卡 /…
confidence: tentative
source_refs:
- knowledge/product-facts/transfer-gift.md#需求分析必确认维度
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:需求分析必确认维度
  legacy_type: section
  legacy_path: product-facts/transfer-gift.md
  legacy_line: 47
  legacy_end_line: 64
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 需求分析必确认维度
  conclusion: 需求分析必确认维度 任何涉及转赠域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。 如果 BRD 未提及某维度，生成 [产品] 追问。 维度 可选值 判断依据 不确认的后果 --- ------ --------
    --------- ------------- TD1 卡类型 外卖卡 / 外卖品牌卡 /…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 需求分析必确认维度

## 定义
需求分析必确认维度 任何涉及转赠域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。 如果 BRD 未提及某维度，生成 [产品] 追问。 维度 可选值 判断依据 不确认的后果 --- ------ -------- --------- ------------- TD1 卡类型 外卖卡 / 外卖品牌卡 /…

## 结构
#### 需求分析必确认维度

> 任何涉及转赠域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。
> 如果 BRD 未提及某维度，生成 [产品] 追问。

| # | 维度 | 可选值 | 判断依据 | 不确认的后果 |
|---|------|--------|---------|-------------|
| TD1 | 卡类型 | 外卖卡 / 外卖品牌卡 / 时尚卡 / 新卡种 | 当前仅三种卡支持转赠（Core层操作类型映射仅覆盖这三种），新卡种需确认完整操作链适配 | 写了不支持的卡类型，或新卡种遗漏操作适配 |
| TD2 | 流程方向 | 发起转赠 / 收礼（履约）/ 过期退回 / 取消（冲正+回滚） | 各方向MQ消息不同（GiveGift.Receive.topic vs GiveGift.Return.topic），充值目标账户不同 | 遗漏逆向路径，资金充错账户 |
| TD3 | 次数限制 | 是否涉及转赠次数变更？新旧限制规则？超限时提示文案？ | 转赠次数是硬约束，通过交易账户服务查询，超限=直接拒绝 | 遗漏限制规则导致用户无法转赠且无提示 |
| TD4 | 红包处理方式 | 核销红包(checkAndConsumeHongBao) / 红包转移(transferHongBao) / 冲正红包(correctHongBao) / 不涉及 | 转赠流程中红包核销、转移、冲正是三个独立操作，失败补偿逻辑各不相同 | 红包状态不一致（已核销未转移/已转移未通知） |
| TD5 | MQ事件触发 | 收礼触发(GiveGift.Receive.topic) / 超时触发(GiveGift.Return.topic) / 本金到账回调(GiftCardRecharge.CallBack) / 充值回滚(RechargeSubmit.rollback.topic) | 转赠域依赖异步MQ驱动状态流转，每个事件触发不同的后续操作链 | 遗漏异步事件处理，订单卡在中间态 |
| TD6 | 异常补偿策略 | 核销成功但下单失败→冲正红包 / 下单成功但充值失败→回滚本金 / 超时未领取→走退回流程 | 非原子操作（核销和下单分步），每个失败节点需要不同的补偿动作 | 资金悬挂（红包已扣但卡未充值） |
| TD7 | 超时规则 | 多长时间算超时未领取？超时后立即退回还是延迟？退回到哪里？ | 超时触发GiveGift.Return.topic，进入退回流程（充值回发起人账户） | 用户不知道何时退回、退到哪里 |
| TD8 | 转赠金额规则 | 最小/最大转赠金额？是否必须为整数？余额不足最低转赠金额时提示什么？ | 金额规则决定转赠入口校验、余额不足处理和失败提示口径 | 用户输入不合法金额无拦截 |
| TD9 | 收礼人限制 | 收礼人需要实名吗？已有同类型卡时直接充入还是新开卡？需要注册京东账号吗？ | 收礼链路依赖收礼人账户、实名和已有卡处理规则，目标不明确会影响履约 | 收礼人无法领取 |
| TD10 | 通知机制 | 发起人/收礼人分别收什么通知（短信/push/站内信）？过期退回时双方各收什么？ | 转赠是双端用户感知流程，发起、收礼、退回各环节通知对象不同 | 用户不知道有人送了礼物 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/transfer-gift.md#需求分析必确认维度` |
