---
schema_version: 1
id: FINANCE-RULE-222
type: business-rule
title: error-codes · P-6xxx 地址管理 / 门店 /…
domain: finance
tags:
- error-codes
- P-6xxx 地址管理 / 门店 / 取
- finance
- finance:error-codes.md#P-6xxx 地址管理 / 门店 / 取消 / 超时
summary: P-6xxx 地址管理 / 门店 / 取消 / 超时
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-6xxx 地址管理 / 门店 / 取消 / 超时
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#P-6xxx 地址管理 / 门店 / 取消 / 超时
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 220
  legacy_end_line: 244
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: P-6xxx 地址管理 / 门店 / 取消 / 超时
  conclusion: P-6xxx 地址管理 / 门店 / 取消 / 超时
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · P-6xxx 地址管理 / 门店 /…

## 定义
P-6xxx 地址管理 / 门店 / 取消 / 超时

## 结构
#### P-6xxx 地址管理 / 门店 / 取消 / 超时

| 错误码 | 内部信息 | 用户提示 |
|--------|---------|---------|
| P-6001 | 新增用户地址失败 | 新增用户地址失败 |
| P-6002 | 修改用户地址失败 | 修改用户地址失败 |
| P-6003 | 查询用户地址详情失败 | 查询用户地址详情失败 |
| P-6004 | 删除用户地址失败 | 删除用户地址失败 |
| P-6005 | 当前账号类型不能通过此方式编辑或查询地址 | 同左 |
| P-6006 | 地址条数过多，请修改或删除 | 地址条数过多，请修改或删除 |
| P-6007 | 添加地址重复提交 | 添加地址重复提交 |
| P-6008 | 未查询到地址信息 | 未查询到地址信息 |
| P-6009 | 该地址与用户不匹配 | 该地址与用户不匹配 |
| P-6101 | 新增用户地址失败 | 新增用户地址失败 |
| P-6102 | 修改用户地址失败 | 修改用户地址失败 |
| P-6103 | 查询用户地址失败 | 查询用户地址失败 |
| P-6104 | 删除用户地址失败 | 删除用户地址失败 |
| P-6105 | 当前账号类型不能通过此方式编辑或查询地址 | 同左 |
| P-6107 | 添加地址重复提交 | 添加地址重复提交 |
| P-6108 | 提交兑换超时异常 | 提交兑换超时异常 |
| P-6109 | 兑换单已取消 | 兑换单已取消 |
| P-6110 | 更新兑换结果为兑换成功失败 | 更新兑换结果为兑换成功失败 |
| P-6232 | ERP订单不允许取消 | ERP订单不允许取消 |
| P-6301 | 没有查到对应的门店信息 | 没有查到对应的门店信息，请检查后重试 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-6xxx 地址管理 / 门店 / 取消 / 超时` |
