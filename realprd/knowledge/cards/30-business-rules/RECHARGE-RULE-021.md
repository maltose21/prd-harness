---
schema_version: 1
id: RECHARGE-RULE-021
type: business-rule
title: recharge · 需求分析必确认维度
domain: recharge
tags:
- 需求分析必确认维度
- recharge
- recharge:需求分析必确认维度
summary: 需求分析必确认维度 任何涉及充值域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。 如果 BRD 未提及某维度，生成 [产品] 追问。 维度 可选值 判断依据 不确认的后果 --- ------ --------
  --------- ------------- CD1 卡类型 E卡 / 超市卡 / 时尚卡…
confidence: tentative
source_refs:
- knowledge/product-facts/recharge.md#需求分析必确认维度
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:需求分析必确认维度
  legacy_type: section
  legacy_path: product-facts/recharge.md
  legacy_line: 81
  legacy_end_line: 95
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 需求分析必确认维度
  conclusion: 需求分析必确认维度 任何涉及充值域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。 如果 BRD 未提及某维度，生成 [产品] 追问。 维度 可选值 判断依据 不确认的后果 --- ------ --------
    --------- ------------- CD1 卡类型 E卡 / 超市卡 / 时尚卡…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 需求分析必确认维度

## 定义
需求分析必确认维度 任何涉及充值域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。 如果 BRD 未提及某维度，生成 [产品] 追问。 维度 可选值 判断依据 不确认的后果 --- ------ -------- --------- ------------- CD1 卡类型 E卡 / 超市卡 / 时尚卡…

## 结构
#### 需求分析必确认维度

> 任何涉及充值域的需求，以下维度必须有明确答案（BRD已给 或 追问确认）。
> 如果 BRD 未提及某维度，生成 [产品] 追问。

| # | 维度 | 可选值 | 判断依据 | 不确认的后果 |
|---|------|--------|---------|-------------|
| CD1 | 卡类型 | E卡 / 超市卡 / 时尚卡 / 外卖卡 / 健康卡 / 家装卡 / 图书卡 / 品牌卡（外卖品牌卡/健康品牌卡）/ 月卡 / 全部 | 每种卡×充值方式=独立活动类型（RechargeActivityTypeEnum），当前40+种，每种定义了支持的操作集合 | 遗漏活动类型配置，不支持的操作被拒绝 |
| CD2 | 充值方式 | 普通充值 / 送礼 / 转赠 / 膨胀金转充 / 信用充 / 周期充 | 不同方式的操作类型集合完全不同（如信用充仅外卖品牌卡支持，周期充仅外卖卡支持） | 混淆资金流或配置了不支持的组合 |
| CD3 | 生命周期环节 | 预占(freeze/preAllocate) / 下单(order) / 获取支付URL / 履约(applyChargeGiftCard) / 回滚(cancelPreAllocate/unfreeze/correctHongBao/rollbackGiftCard) / 全流程 | 状态机严格不可跳步：INIT→RESOURCE_LOCK_SUCCESS→ORDER_SUCCESS→DUI_ZHANG_SUCCESS | 遗漏状态转换或回滚路径，导致订单卡在中间态 |
| CD4 | 幂等与重试 | 是否存在重复请求风险？超重试次数(RETRY_FINAL_DONE)后如何处理？ | RequestIdempotentManager防重复；AsyncRechargeDaemonJob每5秒扫描INIT状态，超重试→终态 | 资金安全问题（重复扣款）或订单永久挂起 |
| CD5 | 回滚补偿范围 | 仅取消预占 / 仅回滚本金 / 仅冲正红包 / 多步组合回滚 | 预占和下单不是原子操作，转赠场景红包核销和下单也非原子，失败时需多步补偿 | 部分资源锁定未释放（库存占用/红包核销未冲正/本金未退回） |
| CD6 | 异步通知与回调 | 需要通知激励下单成功(sendUpdateMsg)？需要赠金发放回调(sendAwardBack)？需要完成通知(sendCompleteMsg)？ | 不同活动类型定义了不同的通知操作集合，遗漏通知导致下游状态不同步 | 激励系统状态不同步，赠金未发放，用户未收到结果通知 |
| CD7 | 资金来源与去向 | 本金来源（支付/膨胀金/转赠红包）/ 充值到哪张卡（自己/收礼人/退回发起人） | 转赠场景充值目标不同（收礼→充对方，退回→充自己），资金流路径差异大 | 充错账户或资金流向不清 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recharge.md#需求分析必确认维度` |
