---
schema_version: 1
id: FINANCE-RULE-527
type: business-rule
title: 诉求自带方案，先验证方案在底层模型里成不成立
domain: finance
tags:
- 假流水
- 待生效效期
- 诉求自带方案
- 底层模型验证
- 积分流水
- finance
- finance-JDG-001
summary: 诉求自带方案时先把方案放回底层模型验证成不成立；不成立别硬磕，回到"它想达成什么"，目的往往有更轻的等价实现。
confidence: tentative
source_refs:
- domains/finance/knowledge/judgment-cards/finance-jdg-001.md#judgment-cards
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-24'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-529
fields:
  legacy_id: finance-JDG-001
  legacy_type: judgment
  legacy_path: domains/finance/knowledge/judgment-cards/finance-jdg-001.md
  legacy_line: 1
  legacy_end_line: 41
  last_verified_basis: legacy_last_verified
  rule_type: judgment
  trigger: judgment-cards
  conclusion: 诉求自带方案时先把方案放回底层模型验证成不成立；不成立别硬磕，回到"它想达成什么"，目的往往有更轻的等价实现。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 诉求自带方案，先验证方案在底层模型里成不成立

## 定义
诉求自带方案时先把方案放回底层模型验证成不成立；不成立别硬磕，回到"它想达成什么"，目的往往有更轻的等价实现。

## 结构
---
schema_version: 1
id: finance-JDG-001
type: judgment
title: 诉求自带方案，先验证方案在底层模型里成不成立
domain: finance
tags: [假流水, 待生效效期, 诉求自带方案, 底层模型验证, 积分流水]
summary: 诉求自带方案时先把方案放回底层模型验证成不成立；不成立别硬磕，回到"它想达成什么"，目的往往有更轻的等价实现。
confidence: pm_confirmed
source_refs:
  - "domains/finance/knowledge/business-rules.md#订单状态规则"
last_verified: 2026-06-24
related: [finance-JDG-003]
---

### 判断卡：诉求自带方案，先验证方案在底层模型里成不成立

> **覆盖判断**：BRD/诉求自带方案时，先判这个方案在系统底层模型里成不成立，再决定接不接
> **来源**：BRD评审-生活服务包需求又来了！（2026-06-24，参与：王赫/邱语韬/邹晓佳/崔兆明）· 沉淀自 requirement-judgment-cases.md C1 迁移
> ⚠️ 快照可能落后当前代码，涉及关键改动前回源码复核

#### 原始诉求

用户续费年卡后积分没变化会投诉，能不能生成一条"假流水"提示"已获得12积分，将于X月生效"？

#### 判断依据（思考回放）

- 诉求把方案("做假流水")和目的捆在一起说了——先把方案拆出来单独验证，别直接接。
- 把"假流水"放回积分流水的底层模型：真流水生效时系统会生成自己的 ID，假流水没有；真的下来要么覆盖假的、要么删假的，但假 ID 和真 ID 对不上，货管侧看的是真流水也对不上 → 这个方案在模型里是个死结。
- 不卡在死结上，退回去问它**到底想达成什么**：让用户感知到"有一笔积分在路上、还没生效"。这个目的根本不依赖"假流水"这个形式。
- 系统里已经有"待生效效期"这个数据 → 直接读它，在流水页顶部挂一个提示条（不写进真实流水、不生成 ID、货管侧不受影响）。
- 落地收口：吸顶提示条，只提醒最近一笔待生效，实时更新（退卡后顶替）。

#### 能搬走的

诉求自带方案时，先把方案放回底层模型验证成不成立；不成立别在方案上硬磕，回到"它想达成什么"，目的往往有更轻的等价实现。

#### 关联

- 案例库路由文件：`requirement-judgment-cases.md`
- 同族判断卡：[[finance-JDG-003]]（底层模型当尺子）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/judgment-cards/finance-jdg-001.md#judgment-cards` |

关联卡：
- `FINANCE-RULE-529`
