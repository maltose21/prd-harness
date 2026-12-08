---
schema_version: 1
id: FINANCE-RULE-627
type: business-rule
title: thinking-factors · 限购类因子（LIM）★fin…
domain: finance
tags:
- thinking-factors
- 限购类因子（LIM）★fin-point
- CN7
- DISP11
- E6
- LIM1
- LIM2
- LIM3
summary: 限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-612
- FINANCE-RULE-628
- FINANCE-RULE-629
- FINANCE-RULE-631
- FINANCE-RULE-632
- FINANCE-RULE-633
- FINANCE-RULE-635
fields:
  legacy_id: finance:thinking-factors.md#限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 182
  legacy_end_line: 201
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
  conclusion: 限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 限购类因子（LIM）★fin…

## 定义
限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★

## 结构
#### 限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★

> 限购是 fin-point-mall 订单六子域之一（与订单主体/物流/支付/操作/日志平级），积分商城兑换的核心准入。原框架只散在 P1(配置区间)/CN7(退分返资格)，无独立校验骨架。
> 当 PRD 涉及"限购/限领/每人限/活动限量/资格次数"时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| LIM1 | 限购维度 | 按什么维度限——pin/账号、商品、活动、还是组合？日限/月限/活动期总限/永久限？多维度叠加时如何取交集？ | 限购口径不清，超兑或误拦 |
| LIM2 | 计数累加与回滚 | 兑换成功时限购计数何时+1（提交/支付/履约）？取消/退单/过期退时计数是否-1回滚（与CN7退分返资格配对）？回滚失败如何补偿？ | 计数不准：已退但占额度，或未退却释放额度被刷 |
| LIM3 | 跨活动/跨商品共享 | 限购额度是单活动独立，还是多活动/多商品共享一个池？共享时如何分配与扣减？ | 共享额度被某活动占满拖累其他 |
| LIM4 | 与库存预占的关系 | 限购校验在库存预占之前还是之后？两者都过才算占用成功？某一个失败时另一个如何释放？ | 占了限购没占到库存(或反之)，额度悬挂 |
| LIM5 | 校验时机与并发 | 限购校验放哪个节点（加车/提交/支付）？高并发同一用户并发兑换如何防突破限购（原子校验+计数）？ | 并发突破限购 |
| LIM6 | 超限文案与降级 | 达到限购时 C 端展示什么（置灰/提示"已达上限"/隐藏）？老用户历史已超新规上限如何处理？ | 用户困惑/历史数据冲突 |

> **💡 LIM2 理想示例**：如果 PM 写了会长这样 —— "限购计数在兑换提交成功时+1（与库存预占同事务）；取消/退单/过期退时计数-1（与积分回滚、库存归还在同一补偿链路，三者要么全成功要么全回滚）；计数回滚失败进重试队列+对账，防'已退积分但限购额度未释放'导致用户无法再兑。"
>
> 🔗关联因子：LIM2↔CN7(退分与返限购资格解耦/配对)，LIM4↔STK1(限购校验与库存预占的先后与释放)，LIM5↔E6(并发限购靠幂等+原子计数)，LIM1↔P1(限购数值是配置)，LIM6↔DISP11(达限是判定型展示字段)

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★` |

关联卡：
- `FINANCE-RULE-612`
- `FINANCE-RULE-628`
- `FINANCE-RULE-629`
- `FINANCE-RULE-631`
- `FINANCE-RULE-632`
- `FINANCE-RULE-633`
- `FINANCE-RULE-635`
