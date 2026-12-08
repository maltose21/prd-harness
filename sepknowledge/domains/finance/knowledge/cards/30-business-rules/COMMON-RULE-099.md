---
schema_version: 1
id: COMMON-RULE-099
type: business-rule
title: thinking-factors-generic · 状态机类因子
domain: common
tags:
- thinking-factors-generic
- 状态机类因子
- E3
- E5
- SM1
- SM2
- SM3
- SM4
summary: 状态机类因子
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#状态机类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#状态机类因子
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 195
  legacy_end_line: 214
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 状态机类因子
  conclusion: 状态机类因子
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 状态机类因子

## 定义
状态机类因子

## 结构
#### 状态机类因子

当 PRD 中涉及"状态""流程""异步""订单"等有状态流转的场景时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| SM1 | 状态机完整性 | 兑换订单有哪些状态（待提交/兑换中/兑换成功/兑换失败/已退单）？每个状态的下一步？有没有从"兑换中"无法到任何终态的情况？ | 订单卡在中间状态 |
| SM2 | 异步超时 | 异步任务多久执行一次？回调超时多久算失败？"兑换中"最长保持多久后人工介入？ | 订单长时间挂起 |
| SM3 | 终态定义 | "兑换成功""兑换失败""已退单"是终态吗？终态后发现异常能否回退？ | 终态后异常恢复无路径 |
| SM4 | 失败分支非对称路由 | 失败发生在"已提交副作用"之前还是之后？库存预占失败（未占资源）→直接终态不补偿？积分扣减失败（已占库存）→进"待回滚"触发补偿？每个失败点按"前置已提交了哪些副作用"决定走干净终态还是补偿终态？ | 资源/库存悬挂未释放 |
| SM5 | 异步驱动机制（轮询pull vs 事件push） | 状态推进靠后台守护任务定时扫描（pull：频率？间隙用户看到什么？多worker并发同一单是否需分布式锁去重？），还是靠上游MQ事件触发（push：哪些事件topic？各触发什么链？漏/重消息如何处理→handler幂等）？ | 误判机制导致漏处理/重复处理/用户无反馈 |
| SM6 | 超重试终态 | 异步任务对同一单重试几次？超过后进"独立终态"（区别于正常失败终态）还是无限重试？ | 异常单无限重试占资源 或 静默丢失 |

> **💡 SM4 理想示例**：如果 PM 写了会长这样 —— "库存预占失败直接进终态（不重试，无副作用）；积分扣减失败进'待回滚'触发补偿（释放预占）。失败按已提交副作用边界非对称路由"。
> **💡 SM5 理想示例**：如果 PM 写了会长这样 —— "兑换状态推进靠守护任务每5秒扫描待处理订单逐步推进（轮询型）；履约结果靠履约系统MQ事件触发（事件型）。两种机制的产品追问不同"。
>
> 🔗关联因子：SM1↔E3（状态机中间状态决定回滚范围），SM4↔E3（失败副作用边界决定回滚哪些步骤），SM2↔E5（异步超时和重试策略关联），SM3↔T3（终态行为和到期行为都是资产最终处置），SM6↔E5（重试上限和超时终态）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#状态机类因子` |
