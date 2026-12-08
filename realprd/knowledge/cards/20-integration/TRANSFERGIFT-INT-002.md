---
schema_version: 1
id: TRANSFERGIFT-INT-002
type: integration
title: transfer-gift · 上下游依赖
domain: transfer-gift
tags:
- 上下游依赖
- transfer-gift
- transfer-gift:上下游依赖
summary: 上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 上游输入 红包核销服务 核销/冲正 稳定 上游输入 红包发放服务 红包转移/规则验证 稳定 上游输入 礼品卡下单服务
  下单/回滚 稳定 上游输入 交易账户服务 转赠次数限制查询 稳定 下游输出 送礼/收…
confidence: tentative
source_refs:
- knowledge/product-facts/transfer-gift.md#上下游依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: transfer-gift:上下游依赖
  legacy_type: section
  legacy_path: product-facts/transfer-gift.md
  legacy_line: 31
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 上下游依赖

## 定义
上下游依赖 方向 系统/模块 交互内容 备注 ------ ---------- --------- ------ 上游输入 红包核销服务 核销/冲正 稳定 上游输入 红包发放服务 红包转移/规则验证 稳定 上游输入 礼品卡下单服务 下单/回滚 稳定 上游输入 交易账户服务 转赠次数限制查询 稳定 下游输出 送礼/收…

## 结构
#### 上下游依赖

| 方向 | 系统/模块 | 交互内容 | 备注 |
|------|----------|---------|------|
| 上游输入 | 红包核销服务 | 核销/冲正 | 稳定 |
| 上游输入 | 红包发放服务 | 红包转移/规则验证 | 稳定 |
| 上游输入 | 礼品卡下单服务 | 下单/回滚 | 稳定 |
| 上游输入 | 交易账户服务 | 转赠次数限制查询 | 稳定 |
| 下游输出 | 送礼/收礼前端 | 转赠状态、领取入口 | — |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/transfer-gift.md#上下游依赖` |
