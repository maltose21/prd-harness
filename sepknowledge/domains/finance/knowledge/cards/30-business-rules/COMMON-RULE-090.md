---
schema_version: 1
id: COMMON-RULE-090
type: business-rule
title: thinking-factors-generic
domain: common
tags:
- thinking-factors-generic
- 需求思考因子项
- 跨域通用因子族
- 本文件是
- 领域通用
- 的需求思考因子库
- 示例取自积分商城但因子族本身跨域适用
- 积分商城域专属因子族
summary: 需求思考因子项（跨域通用因子族） 本文件是 领域通用 的需求思考因子库，示例取自积分商城但因子族本身跨域适用。 积分商城域专属因子族（STK/LIM/CN/AMEND/OW/AUTH/MS7-8/TR8-10/E8/P8-11）见
  domains/finance/knowledge/thinking-factors.…
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 1
  legacy_end_line: 18
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 需求思考因子项（跨域通用因子族） 本文件是 领域通用 的需求思考因子库，示例取自积分商城但因子族本身跨域适用。 积分商城域专属因子族（STK/LIM/CN/AMEND/OW/AUTH/MS7-8/TR8-10/E8/P8-11）见
    domains/finance/knowledge/thinking-factors.…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic

## 定义
需求思考因子项（跨域通用因子族） 本文件是 领域通用 的需求思考因子库，示例取自积分商城但因子族本身跨域适用。 积分商城域专属因子族（STK/LIM/CN/AMEND/OW/AUTH/MS7-8/TR8-10/E8/P8-11）见 domains/finance/knowledge/thinking-factors.…

## 结构
### 需求思考因子项（跨域通用因子族）

> 本文件是**领域通用**的需求思考因子库，示例取自积分商城但因子族本身跨域适用。

> 积分商城域专属因子族（STK/LIM/CN/AMEND/OW/AUTH/MS7-8/TR8-10/E8/P8-11）见 `domains/finance/knowledge/thinking-factors.md`；全局导航见 `domains/finance/knowledge/factor-index.md`。本文件只收**领域通用**因子族：C(计算)/S(选取)/P1-7(配置)/G(分群)/T(时间)/MS1-6(多策略)/TR1-7(透传)/E1-7(异常)/SM(状态机)/CROSS·VT·F1(跨调用)/DISP(展示)/MG(迁移分工)/COMP(补偿)。
>
> 当 PRD 中出现以下**概念类型**时，PM 必须展开对应的**因子项**逐一确认。
> 因子项不是具体规则（规则在 applications/<module>/knowledge 和 domains/finance/knowledge 里），而是"遇到这类概念时应该想到什么"。
> 来源：移植自卡中台 7 份已上线 PRD 的产品思维模式提炼。
>
> ⚠️ **因子项的追问形式、关联对、模块映射是领域通用的，原样适用积分商城**。
> 2026-06-22 训练校准：本文件已用 33 篇积分商城 PRD 训练——通用因子族经验证领域通用且适用积分商城；积分商城域专属因子族（STK库存/CN6-11逆向/TR8-10传标/E8错误码/AUTH鉴权/AM改单/OW5-8转赠/P8-11配置）见 `domains/finance/knowledge/thinking-factors.md`，多数附真实场景理想示例。
>
> **图例**：💡理想示例 = 该因子的应有写法（积分商城场景）；**💡是"一种合格写法"，非"唯一正确答案"——勿当铁律** | 🔗关联 = 经常需要配合检查的因子
> **快速定位**：先查 `domains/finance/knowledge/factor-index.md`（全因子单表+频率分层🔴🟡🟢），按需求类型定位该扫哪些，再回本文件看追问形式。本文件是"定义详解"，index 是"导航速查"。域专属因子的定义详解在 `domains/finance/knowledge/thinking-factors.md`。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#文件引言` |
