---
schema_version: 1
id: COMMON-RULE-100
type: business-rule
title: thinking-factors-generic · 展示类因子（…
domain: common
tags:
- thinking-factors-generic
- 展示类因子（"我的"/商品列表/库存展示
- DISP1
- DISP10
- DISP11
- DISP2
- DISP3
- DISP4
summary: 展示类因子（"我的"/商品列表/库存展示域）
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#展示类因子（"我的"/商品列表/库存展示域）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#展示类因子（"我的"/商品列表/库存展示域）
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 232
  legacy_end_line: 256
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 展示类因子（"我的"/商品列表/库存展示域）
  conclusion: 展示类因子（"我的"/商品列表/库存展示域）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 展示类因子（…

## 定义
展示类因子（"我的"/商品列表/库存展示域）

## 结构
#### 展示类因子（"我的"/商品列表/库存展示域）

当 PRD 涉及"列表""详情""汇总""展示""卡包"等展示场景时，逐项确认：

| # | 因子项 | 追问形式 | 不确认后果 |
|---|--------|---------|-----------|
| DISP1 | 列表排序规则 | 按什么排序（积分价/库存/上架时间/销量）？可配置？不同端是否一致？ | 用户看到的顺序不符预期 |
| DISP2 | 分页与加载 | 一次拉几条？分页还是下拉加载？首屏加载哪些（先汇总再异步加载列表？）？ | 性能问题或体验割裂 |
| DISP3 | 空状态展示 | 无数据时展示什么？某类为空时隐藏还是展示"暂无"？加载失败展示什么？ | 用户看到空白页 |
| DISP4 | 部分失败降级展示 | 多源聚合中部分源失败：展示已得+失败提示？整体报错？静默只展示成功的？ | 用户看到不完整数据无提示 |
| DISP5 | 多源聚合的首屏优先级+新鲜度容忍度（产品视角）| 哪些字段首屏必达、哪些可异步后加载？高QPS触点（大促/直播间）可容忍数据多旧（缓存非实时）？偏旧时口径（列表展旧值→点进详情拦截兜底）？（串并行/缓存架构属研发🔧，产品定优先级+容忍度）| 高QPS页面加载慢，或展示过期数据无兜底 |
| DISP6 | 分组聚合（group-by+组内聚合量） | 汇总是单一总数还是按子类型分组？分组维度？每组返回哪些聚合量？组间组内怎么排序？ | 汇总数据混乱、分类不清 |
| DISP7 | 汇总值vs明细逐笔 | 同一资产既要汇总又要明细逐笔？两层都要定义？汇总是各明细之和吗？明细带哪些属性？ | 汇总与明细对不上/明细属性丢失 |
| DISP8 | 展示层聚合实体 | 是否支持聚合展示（同类多项合并为一项）？聚合后口径？展开后排序？ | 用户不知有多少项/聚合口径不清 |
| DISP9 | 历史记录展示时限 | 已过期/失效的展示多久？可用和历史是否分列？用户能否删除历史记录？ | 列表越来越长含大量废数据 |
| DISP10 | 多端一致性 | H5 和 App 能力是否等同？某端是否有独有能力？双端排序/分页/字段是否一致？ | 一端遗漏适配，双端体验不一致 |
| DISP11 | 判定型展示字段（展示≠纯透传）| 展示字段里哪些是**判定结果**而非数据透传（"是否可兑""库存紧张""已抢光"）？其判定逻辑是否回挂决策骨架（F1屏蔽/M4不做条件/库存阈值）穷举？ | 把判定当展示，漏掉判定逻辑分解 |

> **💡 DISP4 理想示例**：如果 PM 写了会长这样 —— "商品列表聚合库存(积分商城自管)+价格(活动配置)，若价格源超时则展示库存+'价格加载中'占位，不整体报错"。
> **💡 DISP5 理想示例**（双架构相关）：如果 PM 写了会长这样 —— "列表数据 jd-sep 与 fin-point-mall 各返一部分，并行调用取并集；高QPS活动页加分级缓存"。
>
> 🔗关联因子：DISP5↔E2(降级vs等待)，DISP6↔DISP1(分组后组内排序)，DISP7↔T1-T5(明细逐笔的有效期)，DISP8↔VT1(聚合按类型)，DISP10↔M9(多端归属)，DISP4↔TR3(部分源失败=缺值处理)

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#展示类因子（"我的"/商品列表/库存展示域）` |
