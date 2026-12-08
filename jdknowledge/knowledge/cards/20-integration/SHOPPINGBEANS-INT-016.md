---
schema_version: 1
id: SHOPPINGBEANS-INT-016
type: integration
title: admin.shoppingbeans.jd.local · ev…（3）
domain: shoppingbeans
tags:
- events
- TRD-批次2-购物返豆
- shoppingbeans
- admin.shoppingbeans.jd.local:events#TRD-批次2-购物返豆
summary: '[TRD-批次2-购物返豆] - 订单完成MQ进入 OrderTaskWorkServiceImpl 计算work，计算后生成订单发豆任务；DongSchedule版本通过load/execute常驻任务拉取和处理待办数据。（来源:TRD-2025-Q2-37-指数交易work重试优化+TRD-2026-H2-13-…'
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/events.md#TRD-批次2-购物返豆
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:events#TRD-批次2-购物返豆
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/events.md
  legacy_line: 13
  legacy_end_line: 29
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  upstream: admin.shoppingbeans.jd.local
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · ev…（3）

## 定义
[TRD-批次2-购物返豆] - 订单完成MQ进入 OrderTaskWorkServiceImpl 计算work，计算后生成订单发豆任务；DongSchedule版本通过load/execute常驻任务拉取和处理待办数据。（来源:TRD-2025-Q2-37-指数交易work重试优化+TRD-2026-H2-13-…

## 结构
#### [TRD-批次2-购物返豆]

- 订单完成MQ进入 `OrderTaskWorkServiceImpl` 计算work，计算后生成订单发豆任务；DongSchedule版本通过load/execute常驻任务拉取和处理待办数据。（来源:TRD-2025-Q2-37-指数交易work重试优化+TRD-2026-H2-13-购物返利worker积压上线,代码已验证OrderTaskWorkServiceImpl.load/execute/handleTaskV2）
- 退款完成MQ进入退款逆向链路，先查询既有发豆流水，匹配后再插入扣豆/扣分任务，避免未发豆先扣回。（来源:TRD-2025-Q2-33-手动领豆退款漏洞,代码已验证RefundAccountTaskWorkServiceImpl/RefundGreenTaskWorkServiceImpl）
- 多倍返审批回调订阅 `base_process_operate`，活动审批状态变化会驱动活动规则状态与缓存后续处理。（来源:TRD-2025-Q2-16-多倍返配置文件,业务描述未代码确认）
- 多倍返活动缓存通过binlake同步MQ刷新，预返本地缓存和活动规则缓存需要与数据库变更保持最终一致。（来源:TRD-2025-Q2-16-多倍返配置文件,代码已验证RebateActivityRefreshCacheWorkServiceImpl/RebateActivityCacheHelper）
- 多倍返文件处理任务由独立worker分组消费活动文件日志，处理商家/运营导入的活动业务数据。（来源:TRD-2025-Q2-16-多倍返配置文件+TRD-2025-Q2-34-plus多倍返上线,代码已验证RebateActivityFileProcessWorkServiceImpl）
- 购物车/商详预返调用 `ShoppingBeansRpcServiceImpl.queryPredictPoints` 时，会异步查询SKU商业化积分信息，主计算链路同时执行大盘与扩展点预返。（来源:TRD-2025-Q2-29-商详屏蔽返豆信息+TRD-2026-H2-9-购物车预返豆批量查询接口,代码已验证ShoppingBeansRpcServiceImpl.asyncQuerySkuBizPoints）
- 批量订单查询 `ShoppingBeansRpcServiceImpl.queryOrderSendBeansList` 使用CompletableFuture并发调用订单发豆详情，不新建MQ。（来源:TRD-2025-Q2-30-批量订单查京豆,代码已验证ShoppingBeansRpcServiceImpl.queryOrderSendBeansList）
- 七鲜/买菜订单不写 `order_jpeas_mq`，因此不会执行发积分消息worker，事件链路止于指定豆池发豆和台账记录。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）
- 青绿订单完成消息由青绿计算work识别并生成青绿发分任务；青绿退款完成消息由退款扣分work处理。（来源:TRD-2025-Q3-13-青绿返分设计,代码已验证OrderGreenCalcTaskServiceImpl/RefundGreenTaskWorkServiceImpl）
- 青绿HBase迁移期间写入链路按开关控制新老表双写或单写，查询链路按开关控制读新表或回落老表。（来源:TRD-2025-Q4-青绿HBase迁移,代码已验证HbaseWorkService）
- 不返豆原因历史清理由 `CalcFilterReasonLogCleanupJob` 通过DongSchedule触发，按表序删除超过保留期的数据并输出清理日志。（来源:TRD-2025-Q4-购物不返豆原因记录表系分,代码已验证CalcFilterReasonLogCleanupJob）
- 订单完成防重表和退款完成防重表历史清理通过DongSchedule治理，默认保留近一年数据，减少磁盘告警。（来源:TRD-2025-Q4-历史数据删除接入DongSchedule系分,代码已验证DuccWorkerConfig/OrderFinishMqRepeatCleanServiceImpl/RefundFinishMqRepeatCleanServiceImpl）
- 购物返利worker积压扫描新增待处理数据扫描日志和积压关键字监控，且停用两个冗余积压扫描任务。（来源:TRD-2026-H2-13-购物返利worker数据积压sql上线方案）
- 订单计算、写账和发放worker使用动态限流Key控制吞吐，例如计算work、保存ACF、发豆work分别获取对应限流令牌。（来源:TRD-2025-Q2-37-指数交易work重试优化,代码已验证DynamicRateLimiter/ERateLimiterKey）
- 施坦威发豆不计费命中时需要记录监控日志，正向与逆向均需输出可检索关键词以便上线观察。（来源:TRD-2025-Q2-10-施坦威计费最终版,代码已验证BillingServiceImpl.billing）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/events.md#TRD-批次2-购物返豆` |
