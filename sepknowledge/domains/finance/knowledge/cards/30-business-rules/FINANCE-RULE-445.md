---
schema_version: 1
id: FINANCE-RULE-445
type: business-rule
title: error-codes · 8xxx 外部地址 / 四级地址 /…
domain: finance
tags:
- error-codes
- 8xxx 外部地址 / 四级地址 / 家
- finance
- finance:error-codes.md#8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志
summary: 8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 527
  legacy_end_line: 554
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志
  conclusion: 8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 8xxx 外部地址 / 四级地址 /…

## 定义
8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志

## 结构
##### 8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志

| code | 内部信息 | 用户提示 |
|------|---------|---------|
| 8000 | 未知异常 | 未知异常 |
| 8001 | 新增用户地址失败 | 新增用户地址失败 |
| 8002 | 修改用户地址失败 | 修改用户地址失败 |
| 8003 | 查询用户地址详情失败 | 查询用户地址详情失败 |
| 8004 | 删除用户地址失败 | 删除用户地址失败 |
| 8005 | 当前账号类型不能通过此方式编辑或查询地址 | 同左 |
| 8006 | 地址条数过多，请修改或删除 | 地址条数过多，请修改或删除 |
| 8007 | 添加地址重复提交 | 添加地址重复提交 |
| 8008 | 未查询到地址信息 | 未查询到地址信息 |
| 8009 | 该地址与用户不匹配 | 该地址与用户不匹配 |
| 8023 | 抱歉，当前收货地址不支持销售或无货 | 同左 |
| 8024 | 抱歉，当前地址不可兑换或达到兑换上限 | 同左 |
| 8100 | 处理异常 | 处理异常 |
| 8101 | 新增用户地址失败 | 新增用户地址失败 |
| 8102 | 修改用户地址失败 | 修改用户地址失败 |
| 8103 | 查询用户地址失败 | 查询用户地址失败 |
| 8104 | 删除用户地址失败 | 删除用户地址失败 |
| 8105 | 当前账号类型不能通过此方式编辑或查询地址 | 同左 |
| 8107 | 添加地址重复提交 | 添加地址重复提交 |
| 8200 | 获取下级地址列表失败 | 获取下级地址列表失败 |
| 8201 | 家政验资服务调用异常 | 家政验资服务调用异常 |
| 8202 | 家政验资失败，兑换地址非常用地址 | 系统识别到您当前的兑换地址非账户常用收货地址，请您切换为常用收货地址后再尝试兑换～ |
| 8203 | 家政验资失败，近期未消费实物商品 | 您近期未在京东消费过，请您养成良好购物习惯后过几日再来兑换～ |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志` |
