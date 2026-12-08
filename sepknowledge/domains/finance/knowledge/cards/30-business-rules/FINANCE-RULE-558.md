---
schema_version: 1
id: FINANCE-RULE-558
type: business-rule
title: requirement-type-spines · 状态流转类（S…
domain: finance
tags:
- requirement-type-spines
- 状态流转类（STATE）
- finance
- finance:requirement-type-spines.md#状态流转类（STATE）
summary: 状态流转类（STATE）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#状态流转类（STATE）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#状态流转类（STATE）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 71
  legacy_end_line: 89
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 状态流转类（STATE）
  conclusion: 状态流转类（STATE）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 状态流转类（S…

## 定义
状态流转类（STATE）

## 结构
##### 状态流转类（STATE）
**核心动作**：一个实体（兑换订单/库存占用/退单）在多个状态间流转，含正向推进和逆向回退。
**积分商城场景**：兑换下单生命周期（提交→库存预占→积分扣减→履约）、退单、退款发起、回滚、库存预占释放。
**⚠️ 第一道闸——逆向路径辨别（CN5，含"退/回滚"时必判，防越界）**：①兑换提单同步回滚（积分商城职责）②兑换状态机回滚补偿（积分商城职责）③订单取消退款（资金退款走**京东支付平台**、退货物流走 **ERP/京东物流**，**不经过积分商城**，积分商城域不展开，见 `domains/finance/knowledge/product-scope.md`「不做什么」）。误把退款/物流纳入积分商城=违反核心原则1（只产出产品级 PRD，不越界）。
> **⚠️ 非退出口（AMEND）**：若"修改"是改一笔进行中订单的要素（改地址/改时间/改数量）而非取消重下，这是**第三种运动"就地修改"**，既非正向也非逆向退——走 AMEND 因子族（AM1-5），不要硬塞进 CN5 各退语义。改地址换仓涉及 STK9 跨仓搬迁。
> **判为③退款/物流路径后怎么办**：积分商城不写完整退款/物流状态机，仅可能有"兑换订单状态同步"等**残余职责**（按待确认项处理）。功能点主体用"显式不做声明块"列出支付平台/ERP 承担的步骤（删除线/否定句），积分商城部分缩到残余动作。不要因为"是个退款需求"就写一个庞大的退款流程——那是越界。
**Step 2-3 构造骨架**：
1. **状态全枚举**（SM1）——列出所有状态（如 待提交/兑换中/兑换成功/兑换失败/已退单），不漏中间态
2. **合法转移**——每个状态的下一步去向，画转移关系；标非法转移
3. **无悬空中间态**（SM1）——检查有没有"进得去出不来"的状态（如卡在"兑换中"无法到任何终态）
4. **失败非对称路由**（SM4）——每个失败点按"前置已提交哪些副作用"决定走向：库存预占失败（无副作用）→干净终态不补偿；积分扣减失败（已占库存）→待回滚态触发补偿
5. **终态定义**（SM3）——哪些是终态？终态后发现异常能否回退？含超重试独立终态（SM6）
6. **回滚范围**（E3）——每个中间状态失败时，已执行的步骤回滚哪些、回滚顺序；**含库存释放/归还**（STK3：取消/退单/超时释放预占，活动结束归还剩余非清零 STK4）
7. **补偿链路**（COMP1-3）——非原子多步操作：失败点→补偿动作→补偿失败的二次兜底；补偿时效；补偿期间用户可见状态
8. **异步驱动机制辨别**（SM5）——守护任务轮询（pull：频率？间隙用户看到什么？多worker去重？）还是MQ事件触发（push：哪些topic？各触发什么链？漏/重消息幂等？）；**过期/退分触发源辨别 CN6**（过期mq vs 退款mq vs 用户主动）
**A级锚点**：SM1状态全枚举 + SM3终态 + SM4失败路由 + E3回滚范围(含STK3库存释放) + (多步则)COMP1补偿链路
**对应因子**：SM1-SM6、COMP1-COMP3、E3-E7、T3到期行为、CN5-CN10逆向辨别、**STK3/STK4库存归还**
**为什么决策类骨架在这里失效**：退单没有"不推条件"可穷举；它的核心是状态完整性。状态机就是骨架本身。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#状态流转类（STATE）` |
