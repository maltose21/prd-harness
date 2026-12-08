---
schema_version: 1
id: FINANCE-RULE-565
type: business-rule
title: requirement-type-spines · 四、类型 ×…
domain: finance
tags:
- requirement-type-spines
- 四、类型 × 颗粒度等级（A/B/C）
- finance
- finance:requirement-type-spines.md#四、类型 × 颗粒度等级（A/B/C）
summary: 四、类型 × 颗粒度等级（A/B/C）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#四、类型 × 颗粒度等级（A/B/C）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#四、类型 × 颗粒度等级（A/B/C）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 188
  legacy_end_line: 208
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 四、类型 × 颗粒度等级（A/B/C）
  conclusion: 四、类型 × 颗粒度等级（A/B/C）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 四、类型 ×…

## 定义
四、类型 × 颗粒度等级（A/B/C）

## 结构
#### 四、类型 × 颗粒度等级（A/B/C）

各类型的 A 级（研发可直接实现）必要模式组合：

| 类型 | A级 | C级（必返工）|
|------|-----|------------|
| 决策类 | M4完整 + M1/M2拆分 + M6四要素含并列 + M16无模糊复用 | M16模糊 + M4不完整 |
| 决策类(配置型) | P8三层下放完整 + P9历史空值兼容 + P10校验时机 + (运营端)AUTH鉴权 | 配置层级断裂、C端取不到配置 |
| 状态流转类 | SM1状态全枚举 + SM3终态 + SM4失败非对称路由 + E3回滚(含STK3库存释放) + COMP1补偿链路 | 状态机+回滚均缺 |
| 消费写类 | E6幂等键 + STK2扣减校验前置 + CN1扣减顺序(先占库存后扣积分) + COMP1部分成功 | 幂等缺失或库存无下限校验（双重扣减/超卖/为负风险）|
| 展示聚合类 | M10字段来源 + DISP1-4完整 + M12显式不变 | 来源+降级均缺 |
| 转移变体 | OW1权属状态机 + OW5跨账户守恒律 + OW6权属预占实扣释放 + claim/revoke幂等 + OW7风控 + OW3过期回收 | 守恒律缺失(权益复制套现) 或 权属流转缺失 |
| 改单类(AMEND) | AM1可改要素+可改窗口 + AM2改后重校验重计费 + AM3跨仓搬迁原子性(STK9) + AM5改单幂等 | AM3跨仓搬迁无原子(库存蒸发/重复占) 或 改单窗口/幂等缺失 |

**逆向需求专项（任意类型含"退/取消/回滚"）**：必过 CN5 逆向辨别闸（6种退语义对号），缺则直接判 C 级（越界风险）。

**多类型叠加规则**：一个功能点同时命中多个类型（如配置型+审批状态机+迁移overlay）时，**A级锚点取并集**，不是任一类型的A级，而是所有命中类型A级项的合集。
> 样例：活动建档(配置型×审批状态机×AUTH迁移)的A级并集 = P8三层下放+P9历史空值+P10校验时机+AUTH鉴权 **（配置型）** ∪ SM1审批状态全枚举+E8错误码白名单+STK4活动库存分配归还 **（审批状态机）** ∪ AUTH1-5 **（迁移overlay）**。交叉处 P9/E8/STK4 最易漏，要当并集成员显式列出。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#四、类型 × 颗粒度等级（A/B/C）` |
