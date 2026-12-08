---
schema_version: 1
id: FINANCE-RULE-648
type: business-rule
title: P10 校验时机选择（TIMING）
domain: finance
tags:
- P10
- 校验时机选择
- TIMING
- 同一校验放在
- 创建活动时屏蔽
- 用户输入时提示
- 提交兑换时拦截
- finance
summary: 同一校验放在"创建活动时屏蔽 / 用户输入时提示 / 提交兑换时拦截"哪个节点？多节点是否都要？ ⚠️ 跨层校验分工：前端/调用方校验为"体验"（可被绕过，如接口暴露后黑灰产直连），被调方（后端接口）必须自己兜底为"安全"——两者不是二选一而是都要；能前置到扣减前的校验尽量前置（"后验改前验"，避免扣了库存/积分又退…
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#配置类因子（补充：积分商城三层下放）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-P10
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 237
  legacy_end_line: 237
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 配置类因子（补充：积分商城三层下放）
  conclusion: 同一校验放在"创建活动时屏蔽 / 用户输入时提示 / 提交兑换时拦截"哪个节点？多节点是否都要？ ⚠️ 跨层校验分工：前端/调用方校验为"体验"（可被绕过，如接口暴露后黑灰产直连），被调方（后端接口）必须自己兜底为"安全"——两者不是二选一而是都要；能前置到扣减前的校验尽量前置（"后验改前验"，避免扣了库存/积分又退…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P10 校验时机选择（TIMING）

## 定义
同一校验放在"创建活动时屏蔽 / 用户输入时提示 / 提交兑换时拦截"哪个节点？多节点是否都要？ ⚠️ 跨层校验分工：前端/调用方校验为"体验"（可被绕过，如接口暴露后黑灰产直连），被调方（后端接口）必须自己兜底为"安全"——两者不是二选一而是都要；能前置到扣减前的校验尽量前置（"后验改前验"，避免扣了库存/积分又退…

## 结构
| P10 | 校验时机选择（TIMING）| 同一校验放在"创建活动时屏蔽 / 用户输入时提示 / 提交兑换时拦截"哪个节点？多节点是否都要？**⚠️ 跨层校验分工：前端/调用方校验为"体验"（可被绕过，如接口暴露后黑灰产直连），被调方（后端接口）必须自己兜底为"安全"——两者不是二选一而是都要；能前置到扣减前的校验尽量前置（"后验改前验"，避免扣了库存/积分又退的负体验）** | 校验过晚导致库存/体验损失，或过严打断流程；只在前端校验→接口被绕过；扣减后才失败→用户以为成功又被莫名取消 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#配置类因子（补充：积分商城三层下放）` |
