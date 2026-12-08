---
schema_version: 1
id: FINANCE-RULE-511
type: business-rule
title: factor-index · 状态流转/逆向（积分商城高频）
domain: finance
tags:
- factor-index
- 状态流转/逆向（积分商城高频）
- finance
- finance:factor-index.md#状态流转/逆向（积分商城高频）
summary: 状态流转/逆向（积分商城高频）
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#状态流转/逆向（积分商城高频）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#状态流转/逆向（积分商城高频）
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 32
  legacy_end_line: 44
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 状态流转/逆向（积分商城高频）
  conclusion: 状态流转/逆向（积分商城高频）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 状态流转/逆向（积分商城高频）

## 定义
状态流转/逆向（积分商城高频）

## 结构
#### 状态流转/逆向（积分商城高频）
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| SM1-SM6 状态机 | 全枚举/超时/终态/失败非对称路由/轮询vs事件/超重试终态 | 🔴 | 状态流转 | 通用 |
| E1-E8 异常 | 返回/降级/回滚/用户影响/重试/幂等/降级开关/错误码白名单(E8) | 🔴 | 跨类型 | 通用+域 |
| E9 错误码文案映射 | 码→用户可读文案,配置化下放(ducc/shop map),后端加工message,变量拼接 | 🔴 | 跨类型 | 域 |
| CN1-CN4 扣减分摊 | 扣减顺序/不可逆写冲正/分摊归属/取整余数 | 🔴 | 消费写 | 域 |
| CN5 逆向辨别闸 | 6种退语义:退积分/退券/取消/过期退/权属回归=本域;退现金/物流=越界 | 🔴 | 逆向(必过) | 域 |
| CN6-CN9 逆向细分 | 过期退触发源/退分vs返限购解耦/可退窗口/多入口收口防套利 | 🟡 | 逆向 | 域 |
| CN10 并发竞态 | 同资产多操作并发去重+扣不回残值(不含积分发放/余额/过期,越界) | 🟡 | 消费写 | 域 |
| CN11 跨域资源编排 | 序列含外部步骤(现金)以回调为实扣分界 | 🟢 | 消费写 | 域 |
| COMP1-3 补偿 | 补偿链路/时效/可见性(删除类多系统非原子也算) | 🔴 | 状态流转/消费写 | 通用 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#状态流转/逆向（积分商城高频）` |
