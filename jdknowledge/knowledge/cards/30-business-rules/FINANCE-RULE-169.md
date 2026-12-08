---
schema_version: 1
id: FINANCE-RULE-169
type: business-rule
title: 退款前预估过期数与真实退款同序遍历完整未退明细，长有效期批次只占额…
domain: finance
tags:
- 退款前预估过期数与真实退款同序遍历完整未退明细
- 长有效期批次只占额度不计入
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 退款前预估过期数须与真实退款选中相同批次——遍历完整未退明细（与真实退款同序，长有效期批次只占额度不计入即将过期），保证前台展示的已过期/即将过期金额与最终入账一致，不再系统性高估 soonExpiredAmount
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#代码同步2026-11-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R033
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 61
  legacy_end_line: 61
  last_verified_basis: legacy_last_verified
  code_anchor: ReverseMarketingExpireServiceImpl.calcExpiredMarketingBean
  source: code
  repo: marketingbeans
  rule_type: rule
  trigger: 代码同步2026-11-marketingbeans
  conclusion: 退款前预估过期数须与真实退款选中相同批次——遍历完整未退明细（与真实退款同序，长有效期批次只占额度不计入即将过期），保证前台展示的已过期/即将过期金额与最终入账一致，不再系统性高估 soonExpiredAmount
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 退款前预估过期数与真实退款同序遍历完整未退明细，长有效期批次只占额…

## 定义
退款前预估过期数须与真实退款选中相同批次——遍历完整未退明细（与真实退款同序，长有效期批次只占额度不计入即将过期），保证前台展示的已过期/即将过期金额与最终入账一致，不再系统性高估 soonExpiredAmount

## 结构
- [marketingbeans-R033] `ReverseMarketingExpireServiceImpl.calcExpiredMarketingBean`：退款前预估过期数须与真实退款选中相同批次——遍历完整未退明细（与真实退款同序，长有效期批次只占额度不计入即将过期），保证前台展示的已过期/即将过期金额与最终入账一致，不再系统性高估 soonExpiredAmount(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#代码同步2026-11-marketingbeans` |
