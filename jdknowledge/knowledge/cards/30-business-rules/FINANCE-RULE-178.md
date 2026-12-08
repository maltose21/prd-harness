---
schema_version: 1
id: FINANCE-RULE-178
type: business-rule
title: marketingbeans · common-risks · T…（4）
domain: finance
tags:
- common-risks
- TRD-批次6-marketingbeans
- finance
- marketingbeans:common-risks#TRD-批次6-marketingbeans
summary: '[TRD-批次6-marketingbeans] - ScheduledConfig.setTaskExecutors ：代码违约治理后定时任务使用 ThreadPoolTaskScheduler 自定义线程池，线程池大小和关闭等待时间需配置化；新增定时任务不能继续使用无界
  Executors 模式(来源:TRD-2…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/common-risks.md#TRD-批次6-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:common-risks#TRD-批次6-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/common-risks.md
  legacy_line: 39
  legacy_end_line: 45
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次6-marketingbeans
  conclusion: '[TRD-批次6-marketingbeans] - ScheduledConfig.setTaskExecutors ：代码违约治理后定时任务使用 ThreadPoolTaskScheduler 自定义线程池，线程池大小和关闭等待时间需配置化；新增定时任务不能继续使用无界
    Executors 模式(来源:TRD-2…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · common-risks · T…（4）

## 定义
[TRD-批次6-marketingbeans] - ScheduledConfig.setTaskExecutors ：代码违约治理后定时任务使用 ThreadPoolTaskScheduler 自定义线程池，线程池大小和关闭等待时间需配置化；新增定时任务不能继续使用无界 Executors 模式(来源:TRD-2…

## 结构
#### [TRD-批次6-marketingbeans]

- `ScheduledConfig.setTaskExecutors`：代码违约治理后定时任务使用`ThreadPoolTaskScheduler`自定义线程池，线程池大小和关闭等待时间需配置化；新增定时任务不能继续使用无界`Executors`模式(来源:TRD-2025-Q3-10-代码违约治理,代码已验证ScheduledConfig.setTaskExecutors)。
- `JingBeanDaoUmpAspect`：代码违约治理指出数据库操作异常曾出现“期望返回值不为void，实际结果为null”，DAO切面日志不应被误删；降噪或日志删除需求需保留DB异常定位能力(来源:TRD-2025-Q3-10-代码违约治理日志删除,代码已验证JingBeanDaoUmpAspect)。
- TRD-2025-Q1-21带量压测把营销豆台账数据库连接池改为dongdal、线程池改为dongThread；压测需求必须把影子库、影子Jimdb、豆池缓存和用户缓存作为隔离验收项(来源:TRD-2025-Q1-21-带量压测上线,业务描述未代码确认)。
- TRD-2026-H1-29 jimdb版本升级要求京豆台账和营销豆work从`1.0.8-HOTFIX-T1`升至`1.0.9-HOTFIX-T1`，并将Jimdb版本对齐到`2.3.3-BOOT-1`；升级期间需关注缓存读写兼容和回滚版本(来源:TRD-2026-H1-29-jimdb版本升级)。
- TRD-2026-H1-4蓝胖子下线清单显示京豆台账/营销豆work基础镜像从CentOS6/Tomcat老镜像迁到DongBoot镜像且分支需二次合并；镜像治理不能只看CR完成，还需确认worker分支合并和生产镜像一致(来源:TRD-2026-H1-4-蓝胖子下线清单)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/common-risks.md#TRD-批次6-marketingbeans` |
