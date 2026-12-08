---
schema_version: 1
id: FINANCE-RULE-237
type: business-rule
title: pop-bean-man · business-rules · 业…
domain: finance
tags:
- business-rules
- 业务规则要点
- finance
- pop-bean-man:business-rules#业务规则要点
summary: 业务规则要点 - [pop-bean-man-R001] AuthInterceptor.checkUser ：后台访问先校验用户身份，运营能力需求要写角色/权限入口(last verified:2026-11-02)。 -
  [pop-bean-man-R002] AuthInterceptor.checkAdmin…
confidence: tentative
source_refs:
- applications/pop-bean-man/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean-man:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/pop-bean-man/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: pop-bean-man
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [pop-bean-man-R001] AuthInterceptor.checkUser ：后台访问先校验用户身份，运营能力需求要写角色/权限入口(last verified:2026-11-02)。
    - [pop-bean-man-R002] AuthInterceptor.checkAdmin…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pop-bean-man · business-rules · 业…

## 定义
业务规则要点 - [pop-bean-man-R001] AuthInterceptor.checkUser ：后台访问先校验用户身份，运营能力需求要写角色/权限入口(last verified:2026-11-02)。 - [pop-bean-man-R002] AuthInterceptor.checkAdmin…

## 结构
#### 业务规则要点

- [pop-bean-man-R001] `AuthInterceptor.checkUser`：后台访问先校验用户身份，运营能力需求要写角色/权限入口(last_verified:2026-11-02)。
- [pop-bean-man-R002] `AuthInterceptor.checkAdmin`：管理员名单来自配置，超级操作不能默认所有运营可用(last_verified:2026-11-02)。
- [pop-bean-man-R003] `BeanInterfaceApplicationServiceImpl.save`：接口申请会生成授权集合 key，新增接入方要走授权申请(last_verified:2026-11-02)。
- [pop-bean-man-R004] `BeanInterfaceApplicationServiceImpl.update`：接口申请记录可更新，变更类需求需保留原申请记录(last_verified:2026-11-02)。
- [pop-bean-man-R005] `BeanInterfaceApplicationServiceImpl.delete`：接口申请支持逻辑删除，停用不等于物理清除(last_verified:2026-11-02)。
- [pop-bean-man-R006] `TaskAspect.checkTaskIp`：任务执行受指定机器 IP 限制，定时补偿需求要写执行机器约束(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean-man/system_facts/business-rules.md#业务规则要点` |
