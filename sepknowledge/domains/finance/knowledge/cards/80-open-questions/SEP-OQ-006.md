---
schema_version: 1
id: SEP-OQ-006
type: open-question
title: PM-06 确认所有登录用户可发起屏蔽申请是否符合权限要求。
domain: finance
tags:
- PM-06
- finance
- open-question
- 代码同步
summary: /shield/v1/** 被加入 AuthorityInterceptor 排除项，注释为仅 SSO、无功能权限、面向所有用户。
confidence: tentative
source_refs:
- docs/knowledge-updates/2026-12-07/sepknowledge-applied.md#3. PM 冲突逐条对账（8/8，均未裁决）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  conflict_id: PM-06
  repos:
  - newadmin.jpos
  commits:
  - fe1318f0
  blocking: true
  ask_to: PM
  legacy_id: PM-06
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newadmin.jpos/jpos-admin-web/src/main/resources/spring/spring-config-mvc.xml:176-178
gaps:
- 影响
---

# PM-06 确认所有登录用户可发起屏蔽申请是否符合权限要求。

## 问题
确认所有登录用户可发起屏蔽申请是否符合权限要求。

## 现状
/shield/v1/** 被加入 AuthorityInterceptor 排除项，注释为仅 SSO、无功能权限、面向所有用户。

## 待定
不得沿用普通后台功能权限假设。
