---
schema_version: 1
id: SEP-RULE-028
type: business-rule
title: B-NA-04 仅进行中且非审批中活动可申请；新旧时间必填且顺序合…
domain: finance
tags:
- B-NA-04
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: 仅进行中且非审批中活动可申请；新旧时间必填且顺序合法，新结束须晚于原结束且在未来，单次最长一年，原因必填；提交后活动转审批中。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L125-L125
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-04
  repo: newadmin.jpos
  commit:
  - 5488adf32
  - b3387847
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 仅进行中且非审批中活动可申请；新旧时间必填且顺序合法，新结束须晚于原结束且在未来，单次最长一年，原因必填；提交后活动转审批中。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-04
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/InterfaceActivityActionApi.java:675-776
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:2499-2525
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/common/joysky/impl/DouPoolExtensionApplicationJoySkyImpl.java:93-160
gaps:
- 动作
---

# B-NA-04 仅进行中且非审批中活动可申请；新旧时间必填且顺序合…

## 定义
仅进行中且非审批中活动可申请；新旧时间必填且顺序合法，新结束须晚于原结束且在未来，单次最长一年，原因必填；提交后活动转审批中。

## 结构
仅进行中且非审批中活动可申请；新旧时间必填且顺序合法，新结束须晚于原结束且在未来，单次最长一年，原因必填；提交后活动转审批中。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L125-L125` |
