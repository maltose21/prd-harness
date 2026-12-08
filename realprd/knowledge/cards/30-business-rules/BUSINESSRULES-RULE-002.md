---
schema_version: 1
id: BUSINESSRULES-RULE-002
type: business-rule
title: business-rules · 功能点拆分举例
domain: business-rules
tags:
- 功能点拆分举例
- business-rules
- business-rules:功能点拆分举例
summary: 功能点拆分举例 同一能力按场景拆分的判断依据： 判断维度 举例 --------- ------ QPS 量级不同 店铺场景 ~3000 QPS vs 直播场景 ~100 QPS 承接方/研发团队不同 A 团队承接商详页 vs
  B 团队承接直播间 调用方式不同 JSF 内部调用 vs HTTP 对外网关 前置条件有差…
confidence: tentative
source_refs:
- knowledge/domain/business-rules.md#功能点拆分举例
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: business-rules:功能点拆分举例
  legacy_type: section
  legacy_path: domain/business-rules.md
  legacy_line: 18
  legacy_end_line: 30
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 功能点拆分举例
  conclusion: 功能点拆分举例 同一能力按场景拆分的判断依据： 判断维度 举例 --------- ------ QPS 量级不同 店铺场景 ~3000 QPS vs 直播场景 ~100 QPS 承接方/研发团队不同 A 团队承接商详页
    vs B 团队承接直播间 调用方式不同 JSF 内部调用 vs HTTP 对外网关 前置条件有差…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-rules · 功能点拆分举例

## 定义
功能点拆分举例 同一能力按场景拆分的判断依据： 判断维度 举例 --------- ------ QPS 量级不同 店铺场景 ~3000 QPS vs 直播场景 ~100 QPS 承接方/研发团队不同 A 团队承接商详页 vs B 团队承接直播间 调用方式不同 JSF 内部调用 vs HTTP 对外网关 前置条件有差…

## 结构
#### 功能点拆分举例

同一能力按场景拆分的判断依据：

| 判断维度 | 举例 |
|---------|------|
| QPS 量级不同 | 店铺场景 ~3000 QPS vs 直播场景 ~100 QPS |
| 承接方/研发团队不同 | A 团队承接商详页 vs B 团队承接直播间 |
| 调用方式不同 | JSF 内部调用 vs HTTP 对外网关 |
| 前置条件有差异 | 需要入会判断 vs 不需要入会判断 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/domain/business-rules.md#功能点拆分举例` |
