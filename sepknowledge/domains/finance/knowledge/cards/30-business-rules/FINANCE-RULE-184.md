---
schema_version: 1
id: FINANCE-RULE-184
type: business-rule
title: error-codes · P-4xxx 业务配置 / 积分发放…
domain: finance
tags:
- error-codes
- P-4xxx 业务配置 / 积分发放 /
- finance
- finance:error-codes.md#P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿
summary: P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 174
  legacy_end_line: 209
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿
  conclusion: P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · P-4xxx 业务配置 / 积分发放…

## 定义
P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿

## 结构
#### P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿

| 错误码 | 内部信息 | 用户提示 |
|--------|---------|---------|
| P-4001 | 业务类型不存在 | 业务类型不存在 |
| P-4002 | 用户已有其他业务类型的权限，一个用户最多只能有一个业务类型的权限 | 同左 |
| P-4003 | 错误的商家id | 错误的商家id |
| P-4004 | 业务未开通 | 业务未开通 |
| P-4005 | 不支持的发货方式 | 不支持的发货方式 |
| P-4005 | 不支持的商品类型 | 不支持的商品类型 ⚠️ code 与发货方式 P-4005 重复 |
| P-4006 | 超过最大每页查询数量 | 超过最大每页查询数量 |
| P-4007 | 物流公司编码不支持 | 物流公司编码不支持 |
| P-4008 | 经营结构类型不支持 | 经营结构类型只能是 1 或 2，1-单店，2-多级 |
| P-4009 | 上级商户编码异常 | 单店的上级商户编码要么为空，要么为-1 |
| P-4010 | 上级商户编码异常 | 上级商户编码不存在，或类型为单店，或渠道不一致 |
| P-4011 | 数据已存在 | 数据已存在 |
| P-4012 | 7F更新订单数据失败 | 7F更新订单数据失败 |
| P-40121 | 业务组不存在 | 业务组不存在 |
| P-40122 | 积分渠道不存在 | 积分渠道不存在 |
| P-4013 | 积分发放失败 | 积分发放失败 |
| P-4014 | 积分发放回滚失败 | 积分发放回滚失败 |
| P-4015 | 积分消费失败 | 积分消费失败 |
| P-4016 | 积分消费回滚失败 | 积分消费回滚失败 |
| P-4017 | 积分查询失败 | 积分查询失败 |
| P-4018 | 注册豆池失败 | 注册豆池失败 |
| P-4019 | 业务组已存在 | 业务组已存在 |
| P-4020 | 业务组没有分配默认token | 业务组没有分配默认token |
| P-4021 | 提交成功兑换发生错误 | 提交成功兑换发生错误 |
| P-4022 | 卡号中存在非数字 | 卡号中存在非数字 |
| P-4023 | 暂不支持全球购商品兑换，功能很快上线，敬请等待 | 同左 |
| P-4024 | 暂不支持该收货地址，请更换 | 暂不支持该收货地址，请更换 |
| P-4024001 | 更新积分状态失败 | 更新积分状态失败 |
| P-4025 | 支付金额小于税费 | 支付金额小于税费 |
| P-4025001 | 更新发送权益状态失败 | 更新发送权益状态失败 |
| P-4026 | 非常抱歉，您不满足兑换条件，请兑换其他商品 | 同左 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#P-4xxx 业务配置 / 积分发放 / 数据同步 / 取消补偿` |
