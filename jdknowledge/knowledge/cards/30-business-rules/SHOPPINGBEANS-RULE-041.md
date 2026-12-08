---
schema_version: 1
id: SHOPPINGBEANS-RULE-041
type: business-rule
title: 任务积压监控：DUCC按任务配置告警阈值，≤0关闭，默认5，ERR…
domain: shoppingbeans
tags:
- 任务积压监控：DUCC按任务配置告警阈值
- ≤0关闭
- 默认5
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
summary: 后台任务积压监控是独立DongSchedule定时任务，统一扫描约28类后台任务（订单/退款各环节work、发豆台账、黑名单、比率、多倍返文件与缓存、手动领取、发票、状态守护等）的待处理数据量；告警阈值按监控目标类名通过DUCC单独配置，阈值≤0即关闭该任务的积压监控，未配置的任务用默认阈值5；待处理量达到阈值打ER…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#代码同步2026-11-admin.shoppingbeans.jd.local
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R036
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 56
  legacy_end_line: 56
  last_verified_basis: legacy_last_verified
  code_anchor: ABacklogMonitoringService.startBacklogMonitoring
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: 代码同步2026-11-admin.shoppingbeans.jd.local
  conclusion: 后台任务积压监控是独立DongSchedule定时任务，统一扫描约28类后台任务（订单/退款各环节work、发豆台账、黑名单、比率、多倍返文件与缓存、手动领取、发票、状态守护等）的待处理数据量；告警阈值按监控目标类名通过DUCC单独配置，阈值≤0即关闭该任务的积压监控，未配置的任务用默认阈值5；待处理量达到阈值打ER…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 任务积压监控：DUCC按任务配置告警阈值，≤0关闭，默认5，ERR…

## 定义
后台任务积压监控是独立DongSchedule定时任务，统一扫描约28类后台任务（订单/退款各环节work、发豆台账、黑名单、比率、多倍返文件与缓存、手动领取、发票、状态守护等）的待处理数据量；告警阈值按监控目标类名通过DUCC单独配置，阈值≤0即关闭该任务的积压监控，未配置的任务用默认阈值5；待处理量达到阈值打ER…

## 结构
- [admin.shoppingbeans.jd.local-R036] `ABacklogMonitoringService.startBacklogMonitoring`：后台任务积压监控是独立DongSchedule定时任务，统一扫描约28类后台任务（订单/退款各环节work、发豆台账、黑名单、比率、多倍返文件与缓存、手动领取、发票、状态守护等）的待处理数据量；告警阈值按监控目标类名通过DUCC单独配置，阈值≤0即关闭该任务的积压监控，未配置的任务用默认阈值5；待处理量达到阈值打ERROR日志触发外部告警，未达阈值打INFO明细日志(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#代码同步2026-11-admin.shoppingbeans.jd.local` |
