---
schema_version: 1
id: FINANCE-RULE-617
type: business-rule
title: thinking-factors · 改单类因子（AMEND）★第…
domain: finance
tags:
- thinking-factors
- 改单类因子（AMEND）★第三种运动：就
- CN1
- CN10
- CN5
- E6
- SM1
- STK9
summary: 改单类因子（AMEND）★第三种运动：就地修改进行中订单★
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#改单类因子（AMEND）★第三种运动：就地修改进行中订单★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-606
- FINANCE-RULE-615
- FINANCE-RULE-610
- FINANCE-RULE-643
fields:
  legacy_id: finance:thinking-factors.md#改单类因子（AMEND）★第三种运动：就地修改进行中订单★
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 139
  legacy_end_line: 158
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 改单类因子（AMEND）★第三种运动：就地修改进行中订单★
  conclusion: 改单类因子（AMEND）★第三种运动：就地修改进行中订单★
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 改单类因子（AMEND）★第…

## 定义
改单类因子（AMEND）★第三种运动：就地修改进行中订单★

## 结构
#### 改单类因子（AMEND）★第三种运动：就地修改进行中订单★

> 框架原只建模两种运动：**正向流转**（提交→占→扣→履约）和**逆向退/回滚**（CN5）。但"**修改一笔进行中订单的要素而不取消重下**"（改地址/改配送时间/改数量/改收货人）是**第三种运动**——既非正向也非逆向退。
> 来源：泛化检验发现的结构性盲区（改地址换仓场景，2026-06-22）。CN5 各退语义对号无门时，先判这是不是 AMEND。
> 当 PRD 涉及"修改订单/改地址/改时间/改要素/编辑已提交"时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| AM1 | 可改要素清单 + 可改窗口 | 哪些订单要素允许改（地址/配送时间/数量/收货人）？什么状态/时间窗内可改（依赖履约状态：待出库可改、已拣货不可改）？窗口边界谁判定（积分商城 vs ERP回传）？ | 在不可改状态改单导致履约错乱 |
| AM2 | 改后重校验重计费 | 改要素后是否触发重新校验（新地址库存/区域可达）和重新计费（跨区运费变、补差走积分还是现金、补差失败回滚）？还是沿用首次计费？ | 改单后金额/库存与新要素不符 |
| AM3 | 资源横向搬迁原子性 | 改要素若引起资源在两个池间搬迁（换仓释放原仓+重占新仓，STK9）：顺序？蒸发/重复占防护？搬迁失败回滚到改单前？ | 库存蒸发/重复占（见 STK9）|
| AM4 | 与履约推进的竞态 | 用户改单 vs 仓库已开始拣货/发货的竞态如何裁决（谁先谁赢/加锁/改单冻结履约）？状态回传时延导致的误判？ | 改了地址却按老地址发货 |
| AM5 | 改单幂等 | 改单幂等键（订单号+目标值+版本号）？重复提交不重复搬迁/重复计费？并发多次改如何串行？ | 重复释放重占、重复补差 |

> **💡 AM3 理想示例**（改地址换仓）：如果 PM 写了会长这样 —— "改到跨仓地址：先校验新仓库存≥本单量（不足则拦截改单，不释放原仓），再按'先占新仓成功→后释放原仓'顺序搬迁（防蒸发）；新仓占成功但订单地址更新失败→冲正释放新仓、保持原仓不动；改单期间冻结该单履约推进。"
>
> 🔗关联因子：AM1↔SM1(可改窗口=状态闸)+AM↔CN5(改单是逆向辨别闸的"非退"出口)，AM2↔C(重计费)+CN1(补差顺序)，AM3↔STK9(跨仓搬迁)，AM4↔CN10(竞态)+跨域物流状态依赖，AM5↔E6(幂等)

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#改单类因子（AMEND）★第三种运动：就地修改进行中订单★` |

关联卡：
- `FINANCE-RULE-606`
- `FINANCE-RULE-615`
- `FINANCE-RULE-610`
- `FINANCE-RULE-643`
