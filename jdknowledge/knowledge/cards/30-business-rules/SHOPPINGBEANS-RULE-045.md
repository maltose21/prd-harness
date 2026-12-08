---
schema_version: 1
id: SHOPPINGBEANS-RULE-045
type: business-rule
title: admin.shoppingbeans.jd.local · co…（4）
domain: shoppingbeans
tags:
- common-risks
- TRD-批次6-admin.shoppingbeans.jd.local
- shoppingbeans
- admin.shoppingbeans.jd.local:common-risks#TRD-批次6-admin.shoppingbeans.jd.local
summary: '[TRD-批次6-admin.shoppingbeans.jd.local] - TRD-2026-H1-4蓝胖子下线清单显示购物返利work已是DongBoot但仍处于待测试，基础镜像为 java-dongboot-centos7-dongjdk8:v4
  且部署耗时较长；购物返豆治理需求需单独验收worker部署和…'
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md#TRD-批次6-admin.shoppingbeans.jd.local
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:common-risks#TRD-批次6-admin.shoppingbeans.jd.local
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md
  legacy_line: 36
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: admin.shoppingbeans.jd.local
  rule_type: section
  trigger: TRD-批次6-admin.shoppingbeans.jd.local
  conclusion: '[TRD-批次6-admin.shoppingbeans.jd.local] - TRD-2026-H1-4蓝胖子下线清单显示购物返利work已是DongBoot但仍处于待测试，基础镜像为 java-dongboot-centos7-dongjdk8:v4
    且部署耗时较长；购物返豆治理需求需单独验收worker部署和…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · co…（4）

## 定义
[TRD-批次6-admin.shoppingbeans.jd.local] - TRD-2026-H1-4蓝胖子下线清单显示购物返利work已是DongBoot但仍处于待测试，基础镜像为 java-dongboot-centos7-dongjdk8:v4 且部署耗时较长；购物返豆治理需求需单独验收worker部署和…

## 结构
#### [TRD-批次6-admin.shoppingbeans.jd.local]

- TRD-2026-H1-4蓝胖子下线清单显示购物返利work已是DongBoot但仍处于待测试，基础镜像为`java-dongboot-centos7-dongjdk8:v4`且部署耗时较长；购物返豆治理需求需单独验收worker部署和回滚窗口(来源:TRD-2026-H1-4-蓝胖子下线清单)。
- TRD-2026-H1-4蓝胖子下线还涉及商业化豆池报警、积分冻结worker/soa等应用待CR或待确认下线；购物返豆侧不能替其他域承诺下线完成，只能记录自身worker状态(来源:TRD-2026-H1-4-蓝胖子下线清单)。
- TRD-2025-Q1-21带量压测文档提到影子Jimdb、豆池缓存和用户缓存；购物返豆若复用相同缓存治理策略，需确认缓存key隔离后再压测，不能默认沿用营销豆台账配置(来源:TRD-2025-Q1-21-带量压测对外服务台账,业务描述未代码确认)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/common-risks.md#TRD-批次6-admin.shoppingbeans.jd.local` |
