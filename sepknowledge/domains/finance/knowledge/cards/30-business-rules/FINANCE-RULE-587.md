---
schema_version: 1
id: FINANCE-RULE-587
type: business-rule
title: thinking-factors
domain: finance
tags:
- thinking-factors
- 需求思考因子项
- 积分商城域专属因子族
- 通用因子族
- 本文件只收积分商城
- 域专属
- 因子族
- 中出现以下
summary: 需求思考因子项（积分商城域专属因子族） 通用因子族（C/S/G/P1-7/T/MS1-6/TR1-7/E1-7/SM/DISP/COMP/MG 等）见 common/knowledge/thinking-factors-generic.md
  。本文件只收积分商城 域专属 因子族：MS7-8/TR8-10/E8/AUT…
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-factors.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 1
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 需求思考因子项（积分商城域专属因子族） 通用因子族（C/S/G/P1-7/T/MS1-6/TR1-7/E1-7/SM/DISP/COMP/MG 等）见 common/knowledge/thinking-factors-generic.md
    。本文件只收积分商城 域专属 因子族：MS7-8/TR8-10/E8/AUT…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors

## 定义
需求思考因子项（积分商城域专属因子族） 通用因子族（C/S/G/P1-7/T/MS1-6/TR1-7/E1-7/SM/DISP/COMP/MG 等）见 common/knowledge/thinking-factors-generic.md 。本文件只收积分商城 域专属 因子族：MS7-8/TR8-10/E8/AUT…

## 结构
### 需求思考因子项（积分商城域专属因子族）

> 通用因子族（C/S/G/P1-7/T/MS1-6/TR1-7/E1-7/SM/DISP/COMP/MG 等）见 `common/knowledge/thinking-factors-generic.md`。本文件只收积分商城**域专属**因子族：MS7-8/TR8-10/E8/AUTH/CN/AMEND/OW/LIM/STK/P8-11。
>
> 当 PRD 中出现以下**概念类型**时，PM 必须展开对应的**因子项**逐一确认。
> 因子项不是具体规则（规则在 applications/<module>/knowledge 和 domains/finance/knowledge 里），而是"遇到这类概念时应该想到什么"。
> 来源：移植自卡中台 7 份已上线 PRD 的产品思维模式提炼。
>
> ⚠️ **因子项的追问形式、关联对、模块映射是领域通用的，原样适用积分商城**。
> 2026-06-22 训练校准：本文件已用 33 篇积分商城 PRD 训练——新增 STK库存/CN6-11逆向/TR8-10传标/E8错误码/AUTH鉴权/AM改单/OW5-8转赠/P8-11配置 等积分商城专属因子族，多数附真实场景理想示例。少数 💡示例为通用写法（语料中该场景为模板态或缺失），后续 PM 提供更充实 PRD 时用 `/extract-thinking` 继续回填。
>
> **图例**：💡理想示例 = 该因子的应有写法（积分商城场景）；**💡是"一种合格写法"，非"唯一正确答案"——勿当铁律** | 🔗关联 = 经常需要配合检查的因子
> **快速定位**：先查 `domains/finance/knowledge/factor-index.md`（全因子单表+频率分层🔴🟡🟢），按需求类型定位该扫哪些，再回本文件看追问形式。本文件是"定义详解"，index 是"导航速查"。通用因子的定义详解在 `common/knowledge/thinking-factors-generic.md`。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#文件引言` |
