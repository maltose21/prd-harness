---
schema_version: 1
id: THINKINGFACTORS-INT-001
type: integration
title: thinking-factors · 跨调用类因子（Phase C…
domain: thinking-factors
tags:
- 跨调用类因子
- Phase
- C
- 新增
- thinking-factors
- thinking-factors:跨调用类因子（Phase C 新增）
summary: 跨调用类因子（Phase C 新增） 当 PRD 涉及"多阶段调用""上下游传递""二次校验"等跨调用场景时，逐项确认： 因子项 精确化追问形式 不确认后果 --- -------- --------------- -----------
  CROSS1 跨调用结果一致性 商详推荐了档位A，结算二次校验推荐了档位B —…
confidence: tentative
source_refs:
- knowledge/domain/thinking-factors.md#跨调用类因子（Phase C 新增）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: thinking-factors:跨调用类因子（Phase C 新增）
  legacy_type: section
  legacy_path: domain/thinking-factors.md
  legacy_line: 340
  legacy_end_line: 363
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 跨调用类因子（Phase C…

## 定义
跨调用类因子（Phase C 新增） 当 PRD 涉及"多阶段调用""上下游传递""二次校验"等跨调用场景时，逐项确认： 因子项 精确化追问形式 不确认后果 --- -------- --------------- ----------- CROSS1 跨调用结果一致性 商详推荐了档位A，结算二次校验推荐了档位B —…

## 结构
#### 跨调用类因子（Phase C 新增）

当 PRD 涉及"多阶段调用""上下游传递""二次校验"等跨调用场景时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| CROSS1 | 跨调用结果一致性 | 商详推荐了档位A，结算二次校验推荐了档位B —— 提示用户"推荐已变更"？静默用B替换A？还是仍用A？即买即用第一次推了3张卡，结算第二次只推出1张 —— 差异如何处理？ | 用户在结算页看到和商详不同的推荐 |
| VT1 | 实体类型分叉 | E卡 vs 品类购物卡 vs 品牌购物卡的推荐规则差异矩阵是什么？超市卡的档位计算规则和其他卡有何不同？哪些规则是通用的、哪些是卡种特有的？ | 混写多类型规则导致研发逻辑混乱 |
| F1 | 屏蔽/过滤规则 | 屏蔽条件清单（国补/风控/新人价/重逢价/新人券/虚拟组套）是否完整？屏蔽粒度：整单维度还是单SKU维度？屏蔽后的降级：不推卡 vs 推但不展示优惠 vs 返回空？ | 屏蔽范围不清导致误屏蔽或漏屏蔽 |

> **✅ CROSS1 好例子**（PRD-01）："如果推不出档位，或者推出的档位和商详带进来的不同，在结算页需要有对用户的提示" —— 明确了跨调用不一致时要提示。
>
> **✅ CROSS1 好例子**（PRD-01）：首次进结算细分场景表 —— 场景1(本金>)不推、场景2(本金=)返原档位、场景3(本金<)返推荐档位 —— 三种不一致情况逐一定义。
>
> **✅ VT1 好例子**（PRD-02）：按卡种写出了赠金有效期类型矩阵（超市卡=相对、时尚品牌卡=绝对...）—— 差异化写成了矩阵表。
>
> **✅ F1 好例子**（PRD-02）：屏蔽逻辑完整列表 —— 新人价/重逢价/新人券/新老虚拟组套/无活动库存/全部sku可用才下发 —— 屏蔽条件逐条列出。
>
> **✅ F1 好例子**（PRD-07）："仅支持给Cpin推E卡，不支持Bpin" —— 用户类型维度的屏蔽。
>
> 🔗关联因子：CROSS1↔MS3（跨调用不一致往往由策略切换引起），VT1↔P1（不同实体类型的配置范围可能不同），F1↔TR6（屏蔽规则和调用方信息完整度相关——信息不全时如何判断是否屏蔽）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/thinking-factors.md#跨调用类因子（Phase C 新增）` |
