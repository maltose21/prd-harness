---
schema_version: 1
id: COMMON-RULE-101
type: business-rule
title: thinking-factors-generic · 迁移分工/算…
domain: common
tags:
- thinking-factors-generic
- 迁移分工/算法接入类因子（系统职责迁移、
- M8
- M9
- MS4
- P7
- S5
- TR1
summary: 迁移分工/算法接入类因子（系统职责迁移、算法接入、切量——积分商城新老架构迁移高频）
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#迁移分工/算法接入类因子（系统职责迁移、算法接入、切量——积分商城新老架构迁移高频）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#迁移分工/算法接入类因子（系统职责迁移、算法接入、切量——积分商城新老架构迁移高频）
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 257
  legacy_end_line: 276
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 迁移分工/算法接入类因子（系统职责迁移、算法接入、切量——积分商城新老架构迁移高频）
  conclusion: 迁移分工/算法接入类因子（系统职责迁移、算法接入、切量——积分商城新老架构迁移高频）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 迁移分工/算…

## 定义
迁移分工/算法接入类因子（系统职责迁移、算法接入、切量——积分商城新老架构迁移高频）

## 结构
#### 迁移分工/算法接入类因子（系统职责迁移、算法接入、切量——积分商城新老架构迁移高频）

当 PRD 涉及"职责迁移""算法接入""系统分工""切量""灰度""jd-sep↔fin-point-mall 迁移"等场景时，逐项确认：

| # | 因子项 | 追问形式 | 不确认后果 |
|---|--------|---------|-----------|
| MG1 | 逐条所有权迁移分类 | 每条现有规则：留原系统(✅)/迁到新系统(❌→)/转为传数据由新系统决策？迁移分界线：硬性资格校验留原系统，软性优化迁出？迁移的规则是"转为透传"不是"删除"？ | 迁移边界不清，规则被误删而非转移 |
| MG2 | 数据获取归属（上游透传vs下游自取） | 新系统需要的数据由上游透传还是下游自取？优先透传以降低下游耦合？ | 下游耦合过多数据源/口径不一 |
| MG3 | 切量分组设计（含探索臂） | 切几组？是否需要独立随机探索臂（保留少量流量产无偏训练数据）？各组策略？流量比？ | 切量退化为简单AB，无训练数据来源 |
| MG4 | 切量驱动与候选集 | 走新逻辑还是旧逻辑由什么驱动（切量标识位）？命中切量时候选集是否需扩展？未命中走什么？ | 切量路由不明/候选不足 |
| MG5 | 算法接入的运行时降级 | 算法和规则候选如何合并？算法覆盖范围外回退固定逻辑？算法与固定都有结果时谁优先？算法超时/无结果时回退什么？ | 算法不可用时整体推不出 |
| MG6 | 配置先行（先改配置再上线） | 配置/活动变更是否必须先于代码上线？变更顺序写清了吗？ | 上线时序错乱 |
| MG7 | 依赖对接确认状态追踪 | 每个上下游依赖的对接确认状态（已确认/待确认）？强依赖是否加粗？ | 依赖未就绪导致上线阻塞 |

> **💡 MG1 理想示例**（积分商城新老架构迁移）：如果 PM 写了会长这样 —— "兑换能力迁移分工表：风控/资格校验✅留 jd-sep，库存扣减/积分扣减❌→迁 fin-point-mall（jd-sep 透传订单上下文），迁移=转数据非删除"。
>
> 🔗关联因子：MG1↔M9(迁移即职责重新归属)，MG1↔M8(迁移前后新旧对照)，MG2↔TR1+TR2(透传vs自取、来源系统)，MG3↔MS4(切量与实验分组)，MG5↔S5(算法优先固定兜底是级联降级变体)，MG6↔P7(配置变更顺序)

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#迁移分工/算法接入类因子（系统职责迁移、算法接入、切量——积分商城新老架构迁移高频）` |
