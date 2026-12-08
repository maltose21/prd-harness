---
schema_version: 1
id: SHOPPINGBEANS-RULE-038
type: business-rule
title: admin.shoppingbeans.jd.local · bu…（5）
domain: shoppingbeans
tags:
- business-rules
- 代码同步2026-11-admin.shoppingbeans.jd.local
- shoppingbeans
- admin.shoppingbeans.jd.local:business-rules#代码同步2026-11-admin.shoppingbeans.jd.local
summary: '[代码同步2026-11-admin.shoppingbeans.jd.local] - [admin.shoppingbeans.jd.local-R034] SkuDataTypeCheckDomainServiceImpl.checkBeforeOrder
  ：订单前场景（购物车/商详预返、商品采销信息查询）的自…'
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#代码同步2026-11-admin.shoppingbeans.jd.local
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:business-rules#代码同步2026-11-admin.shoppingbeans.jd.local
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 52
  legacy_end_line: 56
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: section
  trigger: 代码同步2026-11-admin.shoppingbeans.jd.local
  conclusion: '[代码同步2026-11-admin.shoppingbeans.jd.local] - [admin.shoppingbeans.jd.local-R034] SkuDataTypeCheckDomainServiceImpl.checkBeforeOrder
    ：订单前场景（购物车/商详预返、商品采销信息查询）的自…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · bu…（5）

## 定义
[代码同步2026-11-admin.shoppingbeans.jd.local] - [admin.shoppingbeans.jd.local-R034] SkuDataTypeCheckDomainServiceImpl.checkBeforeOrder ：订单前场景（购物车/商详预返、商品采销信息查询）的自…

## 结构
#### [代码同步2026-11-admin.shoppingbeans.jd.local]

- [admin.shoppingbeans.jd.local-R034] `SkuDataTypeCheckDomainServiceImpl.checkBeforeOrder`：订单前场景（购物车/商详预返、商品采销信息查询）的自营/POP判断受DUCC灰度开关控制：开启时优先解析上游透传的一级经营模式标 flbusimodel（1=自营、2=POP），解析失败再调商品中台经营模式服务查询，仍取不到兜底老号段判断；开关关闭时整体走老号段判断。灰度期间新旧判定不一致会打错误日志供对比，不影响返回结果(last_verified:2026-11-02)。
- [admin.shoppingbeans.jd.local-R035] `SkuDataTypeCheckDomainServiceImpl.checkAfterOrder`：订单后场景（订单完成计算、退款扣豆、手动领取）的自营/POP判断与订单前同受DUCC灰度开关控制：开启时从购物车服务的SKU扩展标签解析经营模式信息判断自营/POP，取不到兜底老号段判断；新旧判定不一致打含订单号的错误日志。订单后场景依赖调用购物车接口获取SKU扩展标签，属跨服务通道依赖(last_verified:2026-11-02)。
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
