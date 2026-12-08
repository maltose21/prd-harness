---
schema_version: 1
id: SEP-RULE-030
type: business-rule
title: B-NA-06 新增批次申请：活动绑定有效豆池且命中能力位；名单非…
domain: finance
tags:
- B-NA-06
- newadmin.jpos
- business-rule
- 代码同步
- finance
summary: 新增批次申请：活动绑定有效豆池且命中能力位；名单非空、默认最多30万行，逐行校验账号/豆数/单笔阈值，总数服务端重算；受理前查豆池，余额不足或查询失败拒绝。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L131-L131
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L153-L153
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NA-06
  repo: newadmin.jpos
  commit:
  - d9bf92998
  - d933bf1d
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 新增批次申请：活动绑定有效豆池且命中能力位；名单非空、默认最多30万行，逐行校验账号/豆数/单笔阈值，总数服务端重算；受理前查豆池，余额不足或查询失败拒绝。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NA-06
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:123-163
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:182-241
- newadmin.jpos/jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:280-309
- newadmin.jpos/jpos-admin-common/src/main/java/com/jd/jpos/admin/common/ducc/TargetIssueDuccConfig.java:34-78
gaps:
- 动作
---

# B-NA-06 新增批次申请：活动绑定有效豆池且命中能力位；名单非…

## 定义
新增批次申请：活动绑定有效豆池且命中能力位；名单非空、默认最多30万行，逐行校验账号/豆数/单笔阈值，总数服务端重算；受理前查豆池，余额不足或查询失败拒绝。

## 结构
新增批次申请：活动绑定有效豆池且命中能力位；名单非空、默认最多30万行，逐行校验账号/豆数/单笔阈值，总数服务端重算；受理前查豆池，余额不足或查询失败拒绝。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newadmin.jpos.md#L131-L131` |
