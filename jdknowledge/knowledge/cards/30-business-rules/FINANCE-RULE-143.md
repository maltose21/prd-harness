---
schema_version: 1
id: FINANCE-RULE-143
type: business-rule
title: 逆向过期流水查询先用子单定位父单，再计算已过期和即将过期营销豆金额
domain: finance
tags:
- 逆向过期流水查询先用子单定位父单
- 再计算已过期和即将过期营销豆金额
- 回滚
- 冲正
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: 逆向过期流水查询先用子单定位父单，再计算已过期和即将过期营销豆金额；接口缺参或过期时间非法会返回失败
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R012
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_last_verified
  code_anchor: ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail
  source: TRD-批次3
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次3-marketingbeans
  conclusion: 逆向过期流水查询先用子单定位父单，再计算已过期和即将过期营销豆金额；接口缺参或过期时间非法会返回失败
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 逆向过期流水查询先用子单定位父单，再计算已过期和即将过期营销豆金额

## 定义
逆向过期流水查询先用子单定位父单，再计算已过期和即将过期营销豆金额；接口缺参或过期时间非法会返回失败

## 结构
- [marketingbeans-R012] `ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail`：逆向过期流水查询先用子单定位父单，再计算已过期和即将过期营销豆金额；接口缺参或过期时间非法会返回失败(来源:TRD-2025-Q2-4-取消订单虚拟资产退回,代码已验证ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans` |
