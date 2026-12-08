---
schema_version: 1
id: FINANCE-RULE-694
type: business-rule
title: thinking-model-grading · AM 改单（AM…
domain: finance
tags:
- thinking-model-grading
- AM 改单（AMEND，第三种运动：就地
- finance
- finance:thinking-model-grading.md#AM 改单（AMEND，第三种运动：就地修改进行中订单）
summary: AM 改单（AMEND，第三种运动：就地修改进行中订单）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#AM 改单（AMEND，第三种运动：就地修改进行中订单）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#AM 改单（AMEND，第三种运动：就地修改进行中订单）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 193
  legacy_end_line: 200
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: AM 改单（AMEND，第三种运动：就地修改进行中订单）
  conclusion: AM 改单（AMEND，第三种运动：就地修改进行中订单）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · AM 改单（AM…

## 定义
AM 改单（AMEND，第三种运动：就地修改进行中订单）

## 结构
#### AM 改单（AMEND，第三种运动：就地修改进行中订单）
- □ 可改要素清单 + 可改窗口（依赖履约状态：待出库可改/已拣货不可改）
- □ **改后重校验重计费（AM2，新地址库存重校验+跨区运费补差走积分/现金）**
- □ 跨仓搬迁原子性（AM3/STK9：先占新仓成功→后释放原仓，防蒸发；失败回滚改单前）
- □ 与履约推进竞态（AM4：改单冻结履约 vs 仓库已拣的裁决）
- □ 改单幂等（AM5：幂等键=订单号+目标值+版本号，并发改串行）
达标：4/5=✅ | 3/5=⚠️ | 缺AM3跨仓搬迁原子=❌（库存蒸发/重复占）| ≤2/5=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#AM 改单（AMEND，第三种运动：就地修改进行中订单）` |
