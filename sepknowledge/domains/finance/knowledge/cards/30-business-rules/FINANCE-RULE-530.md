---
schema_version: 1
id: FINANCE-RULE-530
type: business-rule
title: 全部/所有"类诉求，先按类型拆开再判
domain: finance
tags:
- 全部所有
- 按类型拆
- 伪需求
- ROI
- 聚焦最痛
- 复用
- finance
- finance-JDG-004
summary: 遇"全部/所有"类诉求先按类型拆开分别判，再用数据/ROI 过滤伪需求，聚焦最痛子集，能复用就不新建。
confidence: tentative
source_refs:
- domains/finance/knowledge/judgment-cards/finance-jdg-004.md#judgment-cards
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-24'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-JDG-004
  legacy_type: judgment
  legacy_path: domains/finance/knowledge/judgment-cards/finance-jdg-004.md
  legacy_line: 1
  legacy_end_line: 38
  last_verified_basis: legacy_last_verified
  rule_type: judgment
  trigger: judgment-cards
  conclusion: 遇"全部/所有"类诉求先按类型拆开分别判，再用数据/ROI 过滤伪需求，聚焦最痛子集，能复用就不新建。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 全部/所有"类诉求，先按类型拆开再判

## 定义
遇"全部/所有"类诉求先按类型拆开分别判，再用数据/ROI 过滤伪需求，聚焦最痛子集，能复用就不新建。

## 结构
---
schema_version: 1
id: finance-JDG-004
type: judgment
title: "全部/所有"类诉求，先按类型拆开再判
domain: finance
tags: [全部所有, 按类型拆, 伪需求, ROI, 聚焦最痛, 复用]
summary: 遇"全部/所有"类诉求先按类型拆开分别判，再用数据/ROI 过滤伪需求，聚焦最痛子集，能复用就不新建。
confidence: pm_confirmed
source_refs: []
last_verified: 2026-06-24
related: []
---

### 判断卡："全部/所有"类诉求，先按类型拆开再判

> **覆盖判断**："把所有X都加上Y"这类大而全诉求怎么拆——按类型拆开、数据过滤伪需求、聚焦最痛子集
> **来源**：BRD评审-生活服务包需求又来了！（2026-06-24，参与：王赫/邱语韬/邹晓佳/崔兆明）· 沉淀自 requirement-judgment-cases.md C4 迁移
> ⚠️ 快照可能落后当前代码，涉及关键改动前回源码复核

#### 原始诉求

把所有售后服务（优惠券、实物、快递、洗衣、家政、问诊、券包……）都加上"已使用/待使用/已过期/已核销"状态展示。

#### 判断依据（思考回放）

- 对"所有服务都要 X"天然警惕——先按类型拆：这些服务的状态来自不同系统、每种的状态流转都不一样，硬拉平成统一 tab 会无限长，成本极高。
- 再追一刀"有没有数据、ROI 在哪"：这可能是个伪需求，得有数据佐证用户真的因为看不到状态而受损，而不是凭感觉。
- 拆到最痛的那一类：超补券占了618兑换量近20%、是客诉最大来源 → 聚焦先解决优惠券一类，其余调研后再说。
- 同时考虑复用而非新建：券的状态权益中心本来就在管，优先引导过去，而不是在本侧重做一套。

#### 能搬走的

遇到"全部/所有"类诉求，先按类型拆开分别判，别让一个方案盖所有场景；再用"有没有数据/ROI"过滤伪需求；最后聚焦最痛的子集，能复用已有能力就不新建。

#### 关联

- 案例库路由文件：`requirement-judgment-cases.md`

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/judgment-cards/finance-jdg-004.md#judgment-cards` |
