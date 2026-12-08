---
schema_version: 1
id: FINANCE-RULE-595
type: business-rule
title: thinking-factors · 跨系统错误码语义白名单（E8…
domain: finance
tags:
- thinking-factors
- 跨系统错误码语义白名单（E8，ERRCO
- E1
- E8
- SM4
- finance
- finance:thinking-factors.md#跨系统错误码语义白名单（E8，ERRCODE-WHITELIST）★产品级裁决，不交研发默认★
summary: 跨系统错误码语义白名单（E8，ERRCODE-WHITELIST）★产品级裁决，不交研发默认★
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#跨系统错误码语义白名单（E8，ERRCODE-WHITELIST）★产品级裁决，不交研发默认★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-596
fields:
  legacy_id: finance:thinking-factors.md#跨系统错误码语义白名单（E8，ERRCODE-WHITELIST）★产品级裁决，不交研发默认★
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 48
  legacy_end_line: 61
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 跨系统错误码语义白名单（E8，ERRCODE-WHITELIST）★产品级裁决，不交研发默认★
  conclusion: 跨系统错误码语义白名单（E8，ERRCODE-WHITELIST）★产品级裁决，不交研发默认★
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 跨系统错误码语义白名单（E8…

## 定义
跨系统错误码语义白名单（E8，ERRCODE-WHITELIST）★产品级裁决，不交研发默认★

## 结构
##### 跨系统错误码语义白名单（E8，ERRCODE-WHITELIST）★产品级裁决，不交研发默认★

> 积分商城调下游系统拿到错误码后，**产品要逐码裁决"宽容放行 vs 阻断"**，不能交研发按默认处理。
> 来源：促销驳回（审批未通过码放行删除）、plus88家政校验（返回码二值裁决）、配置简化（比价拦截）。

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| E8 | 错误码语义白名单 | 下游返回的每个错误码/码族/中间态，产品裁决"放行 vs 阻断 vs 挂起重试"？放行的业务依据是什么（经业务签字）？白名单是否穷举下游全部码，若存在动态码族（如按第三方拼出的码）如何匹配？"未知/发放中/超时"这类非确定终态归入哪条失败路由？出现未登记新码时默认放行还是阻断？归并后客服查询、监控告警、自动下架/风控统计记录原码还是新码，是否会误触发下游动作？ | 误杀（可放行码当阻断）或漏放（该阻断码放行）；动态码族无法登记导致兜底错；未知态被当失败取消；归并新码误触发商品下架/监控告警 |

> **💡 E8 理想示例**：如果 PM 写了会长这样 —— "调促销删除接口：返回'审批未通过'码→放行删除（业务依据：审批未通过的活动商品本就该可清理，否则运营无法继续，已与促销侧签字确认）；返回其他码→阻断并提示。白名单需与促销侧逐码/码族对齐，动态码族按'前缀+来源方'匹配，未登记的新码默认**阻断**（保守，防误删）。'未知/处理中/超时'不当最终失败，进入重试/挂起路由；对外码归并后，监控/自动下架仍记录原始业务原因，避免用户级风控误算成商品失败。"
> 注意：这是"产品对错误码做业务语义分流"，PRD 里用业务语言描述（"审批未通过""库存不足"），不抄具体数字码。
>
> 🔗关联因子：E8↔SM4(失败非对称路由的码级细化)，E8↔E1(失败返回什么)，E8↔核心原则2(业务语言，不抄数字码)

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#跨系统错误码语义白名单（E8，ERRCODE-WHITELIST）★产品级裁决，不交研发默认★` |

关联卡：
- `FINANCE-RULE-596`
