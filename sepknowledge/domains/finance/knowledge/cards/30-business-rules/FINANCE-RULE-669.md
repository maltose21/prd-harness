---
schema_version: 1
id: FINANCE-RULE-669
type: business-rule
title: thinking-model-checklist · 动作类模式检…
domain: finance
tags:
- thinking-model-checklist
- 动作类模式检查（按需求类型必扫，与 M1
- finance
- finance:thinking-model-checklist.md#动作类模式检查（按需求类型必扫，与 M1-M17 平级）
summary: 动作类模式检查（按需求类型必扫，与 M1-M17 平级）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-checklist.md#动作类模式检查（按需求类型必扫，与 M1-M17 平级）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-checklist.md#动作类模式检查（按需求类型必扫，与 M1-M17 平级）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-checklist.md
  legacy_line: 109
  legacy_end_line: 127
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 动作类模式检查（按需求类型必扫，与 M1-M17 平级）
  conclusion: 动作类模式检查（按需求类型必扫，与 M1-M17 平级）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-checklist · 动作类模式检…

## 定义
动作类模式检查（按需求类型必扫，与 M1-M17 平级）

## 结构
#### 动作类模式检查（按需求类型必扫，与 M1-M17 平级）

> 决策类（推荐）以上 18 条 M 模式为主。但状态流转/消费/展示聚合类需求的核心模式不在 M1-M17 里——它们是下面这些。
> **先判需求类型**（见 `domains/finance/knowledge/requirement-type-spines.md`），按类型必扫对应组。

| # | 检查项 | 模式 | 必扫类型 | 达标标准 |
|---|--------|------|---------|---------|
| SM | 状态是否全枚举？每态合法转移？无悬空中间态？终态后异常能否回退？ | 状态机完整性 | 状态流转类 | 状态全列+转移闭合+终态定义(SM1+SM3) |
| COMP | 非原子多步每个失败点回滚哪些？补偿顺序？补偿失败二次兜底？补偿期间用户状态？ | 补偿链路 | 状态流转/消费写类 | 失败点→补偿→二次兜底齐全(COMP1-3) |
| IDEM | 重复请求/重复MQ消费安全吗？幂等键什么字段？扣减顺序？ | 幂等 | 消费写类 | 幂等键明确+重复行为定义(E6) |
| **STK** | **库存预占vs实扣时机？扣减前下限校验？取消/退单/活动结束如何归还(非清零)？缓存与主库一致性？为负兜底？超卖防护？** | **库存治理** | **消费写/状态流转类(涉库存)** | **预占+扣减校验前置+归还触发+缓存一致(STK1/2/3/5)；活动结束归还非清零(STK4)** |
| **AM** | **可改要素清单+可改窗口(依赖履约状态)？改后重校验重计费(跨区运费)？跨仓搬迁原子性(先占新后放原)？与履约推进竞态？改单幂等？** | **改单(第三种运动)** | **改地址/改要素而非取消重下** | **AM1可改窗口+AM3跨仓搬迁原子+AM5幂等(STK9)** |
| **AUTH** | **授权主体迁移(谁签发)？自营vs供应商双身份识别+缺参兜底？跳转鉴权时序+补登录？降级开关+灰度？** | **鉴权迁移** | **运营后台采销工作台(迁移分工overlay)** | **AUTH1主体迁移+AUTH2双身份+AUTH4补登录兜底+AUTH5降级灰度** |
| **DISP** | **排序？分页？空状态？多源部分失败降级？判定型展示字段回挂决策？** | **展示治理** | **展示聚合类** | **排序+空态+部分失败降级齐(DISP1-4)+判定型字段(DISP11)** |
| **OWN** | **权属状态机？领取/撤回幂等？过期回收？双方可见性？跨账户守恒(扣A=增B防复制)？转赠风控(好友校验/收敛检测/同实名)？** | **权属转移(第四种运动)** | **转赠变体** | **权属流转+claim/revoke幂等+过期回收+OW5守恒+OW7风控** |
| **REV** | **含"退/取消/回滚"是否先过CN5逆向辨别(6种退语义对号)？退积分/退券/取消=积分商城，退现金/物流=越界？可退窗口？多入口收口防套利？** | **逆向辨别** | **任意含退/取消的需求** | **CN5对号入座+CN8窗口+CN9收口；误把退款/物流纳入=严重越界** |

**严重度（按类型）**：对应类型的核心动作类模式缺失 → `[严重]`（如消费写类漏 IDEM=双重扣减、漏STK扣减校验=超卖/为负；状态流转类漏 SM=订单卡死；任意含退漏 CN5=越界）。非对应类型则标 — 不适用。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-checklist.md#动作类模式检查（按需求类型必扫，与 M1-M17 平级）` |
