---
schema_version: 1
id: COMMON-RULE-018
type: business-rule
title: business-language-guide · 功能点拆分举例
domain: common
tags:
- business-language-guide
- 功能点拆分举例
- common
- common:business-language-guide.md#功能点拆分举例
summary: 功能点拆分举例
confidence: tentative
source_refs:
- common/knowledge/business-language-guide.md#功能点拆分举例
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:business-language-guide.md#功能点拆分举例
  legacy_type: section
  legacy_path: common/knowledge/business-language-guide.md
  legacy_line: 19
  legacy_end_line: 31
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 功能点拆分举例
  conclusion: 功能点拆分举例
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-language-guide · 功能点拆分举例

## 定义
功能点拆分举例

## 结构
#### 功能点拆分举例

同一能力按场景拆分的判断依据：

| 判断维度 | 举例 |
|---------|------|
| QPS 量级不同 | 积分商城首页推荐 ~5000 QPS vs 活动专区兑换 ~200 QPS |
| 承接方/研发团队不同 | A 团队承接商品管理 vs B 团队承接兑换履约 |
| 调用方式不同 | JSF 内部调用 vs HTTP 对外网关 |
| 前置条件有差异 | 需要活动校验+库存预占 vs 直接兑换 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/business-language-guide.md#功能点拆分举例` |
