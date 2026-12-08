---
schema_version: 1
id: FINANCE-RULE-510
type: business-rule
title: factor-index · 配置类（运营后台高频）
domain: finance
tags:
- factor-index
- 配置类（运营后台高频）
- finance
- finance:factor-index.md#配置类（运营后台高频）
summary: 配置类（运营后台高频）
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#配置类（运营后台高频）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#配置类（运营后台高频）
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 22
  legacy_end_line: 31
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 配置类（运营后台高频）
  conclusion: 配置类（运营后台高频）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 配置类（运营后台高频）

## 定义
配置类（运营后台高频）

## 结构
#### 配置类（运营后台高频）
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| P1-P7 配置值域 | 值域/精度/边界/条目/生效/可编辑/路由 | 🔴 | 配置型 | 通用 |
| P8 三层下放 | man配→shop漏出→C端分支 | 🔴 | 配置型 | 域 |
| P9 历史空值兼容 | 新增配置项历史为空兜底 | 🔴 | 配置型 | 域 |
| P10 校验时机 | 创建屏蔽/输入提示/提交拦截 | 🔴 | 配置型 | 域 |
| P11 C端可调参数 | 滑块值域步长/防抖/上限动态收缩 | 🟢 | 配置型 | 域 |
| AUTH1-5 鉴权迁移 | 主体迁移/双身份/时序/补登录/降级灰度 | 🟡 | 配置型(运营后台) | 域 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#配置类（运营后台高频）` |
