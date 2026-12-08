---
schema_version: 1
id: FINANCE-RULE-034
type: business-rule
title: 提单校验 → 兑换执行的信任链
domain: finance
tags:
- 跨模块
- 提单校验 → 兑换执行的信任链
- XM
- '6'
- 提单校验
- 兑换执行的信任链
- 兑换域完成提单校验后
- 库存
summary: XM-6 提单校验 → 兑换执行的信任链 兑换域完成提单校验后，库存/积分执行是否直接信任？ - ⚠️ [需确认:研发] 是否有独立的二次校验？ --- 四、新老架构（jd-sep ↔ fin-point-mall）路径差异
  PRD 撰写时涉及兑换能力，逐行确认新老架构路径差异。基于 capability-map.m…
confidence: tentative
source_refs:
- domains/finance/knowledge/cross-module-rules.md#cross-module-rules
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-XM-6
  legacy_type: cross_module
  legacy_path: domains/finance/knowledge/cross-module-rules.md
  legacy_line: 100
  legacy_end_line: 127
  last_verified_basis: legacy_index_generated_at
  rule_type: cross_module
  trigger: cross-module-rules
  conclusion: XM-6 提单校验 → 兑换执行的信任链 兑换域完成提单校验后，库存/积分执行是否直接信任？ - ⚠️ [需确认:研发] 是否有独立的二次校验？ --- 四、新老架构（jd-sep ↔ fin-point-mall）路径差异
    PRD 撰写时涉及兑换能力，逐行确认新老架构路径差异。基于 capability-map.m…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 提单校验 → 兑换执行的信任链

## 定义
XM-6 提单校验 → 兑换执行的信任链 兑换域完成提单校验后，库存/积分执行是否直接信任？ - ⚠️ [需确认:研发] 是否有独立的二次校验？ --- 四、新老架构（jd-sep ↔ fin-point-mall）路径差异 PRD 撰写时涉及兑换能力，逐行确认新老架构路径差异。基于 capability-map.m…

## 结构
##### XM-6 提单校验 → 兑换执行的信任链
兑换域完成提单校验后，库存/积分执行是否直接信任？
- ⚠️ [需确认:研发] 是否有独立的二次校验？

---

#### 四、新老架构（jd-sep ↔ fin-point-mall）路径差异

> PRD 撰写时涉及兑换能力，逐行确认新老架构路径差异。基于 capability-map.md（2026-06-26 生态 wave 校正）。

| 环节 | jd-sep 老链路（白名单外）[arch:jd-sep] | fin-point-mall 新链路（白名单内）[arch:fin-point-mall] |
|------|---------------------------------------|--------------------------------------------------------|
| 兑换入口 | ✅ **统一入口**（核心枢纽，按白名单分流）| 由核心枢纽转发进入，**入口不在自己** |
| 兑换下单 | ✅ 枢纽内多步硬编排自处理 | ✅ Saga 编排 |
| 兑换取消 | ✅ 补偿任务扇出回滚 | ✅ Saga 回滚（权益已发放则强制成功跳过补偿）|
| 库存管理 | ✅ master（DB 为真相源）| ✅ 缓存预占 + 异步对账落库 |
| 积分扣减 | ✅ 多后端供应方按渠道选择（京豆租户落京豆账本、非京豆租户落各自会员积分系统）| ✅ 经门面扣分（不经老架构积分发放/发放中台）|
| 积分扣减最终落点 | 京豆租户：经门面 [arch:jifen-soa] → 账本 [arch:jingbean-core]；非京豆租户：各自会员积分系统 | 经门面 [arch:jifen-soa] → 账本 [arch:jingbean-core] |
| 积分渠道 | ✅ 后端选择层 + 返利配置层 | — |
| 权益商品 | ❌ | ✅ 独有（27 类商品当前 9 类有权益适配器）|
| 商品/活动管理 | ✅ master（全量）| 只读（共享库 + 同步）|
| 风控 | ✅ 返利渠道风控（**非独有**，另有发放中台/通兑/新架构权益层风控，见 XM-5）| ✅ 权益层风控 |
| 物流履约 | ✅ 监听 ERP 订单生命周期 | ✅ 并行监听同批 ERP 消息 |
| 退款 | ✅ 仅监听退款消息做积分回滚 | ✅ 仅监听退款消息做积分回滚（从不发起现金退款，见 XM-9）|

> 涉及兑换能力的需求，必须明确落在哪一侧；迁移期需说明双写/数据同步策略（对照 `domains/finance/knowledge/architecture/migration-status.md`）。
> **修正**：旧表「积分扣减→调外部积分系统」「积分台账/渠道→老架构独有」「风控→老架构独有」均不准确，已按分层/并存模型更正（见 XM-4/XM-5/XM-7）。[from:代码]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/cross-module-rules.md#cross-module-rules` |
