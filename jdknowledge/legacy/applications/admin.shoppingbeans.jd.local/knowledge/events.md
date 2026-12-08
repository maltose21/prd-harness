# admin.shoppingbeans.jd.local 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：docs/training/arch-analysis/19-admin_shoppingbeans_jd_local.md（§7）+ worker/prop/mq.properties + application.properties。
> 本仓 MQ 消费与定时 Job 全部在 worker 应用。topic 名取自 mq.properties，技术名仅作内部验证。

## 消费的 MQ（上游 → 本仓 worker）

| topic | 监听器 | 触发时机 | 处理动作 | 来源 |
|-------|--------|---------|---------|------|
| `ODC_L_nn` | OrderCompleteV2MqListener（新版 V2）；OrderFinishMqListener（旧版已 Deprecated） | 订单完成 | 入库去重 → 触发实返计算 | mq.properties:9,39；application.properties:53 |
| `RefundFinishMessage` | OrderRefundMqListenerImpl | 售后退款完成 | 仅 businessType 命中退款类型才处理 → 入库 → 触发逆向扣豆 | mq.properties:15；OrderRefundMqListenerImpl.java:77 |
| `seller_jbeans_change` | PopRatioMqListenerImpl | POP 商家比率变更 | 更新 POP 类目比率缓存 | mq.properties:17 |
| `ODC_L_nn` | OrderGiveListMqListenerImpl | 商品赠豆订单 | 独立豆池按订单+商品发放 | mq.properties:39 |
| `shopping_beans` | ShoppingBeansMqListenerImpl | 购物送豆通用 | 通用送豆处理 | mq.properties:42 |
| `Ivcself_Exchange_ReqInfo` | CommonInvoiceChangeMqListenerImpl | 普票改增票（发票变更） | 查发豆/扣豆流水，重算并调整已发京豆 | mq.properties:54 |
| `ODC_COMPLETE` | （青绿订单完成） | 青绿积分订单完成 | 青绿积分发放 | mq.properties:64 |
| `greenRefundTpoic` | （青绿退款） | 青绿积分退款 | 青绿积分逆向 | mq.properties:65 |
| `shoppingbeanBlackListPre` | BlackListMqListenerImpl | 黑名单同步（大数据） | 刷新黑名单缓存 | mq.properties:68,74 |
| `shoppingbeanAwardConfig` | AwardConfigCacheSyncMqListenerImpl | 送积分配置变更 | 刷新送积分规则缓存 | mq.properties:103 |
| `rebate_activity_sync_topic` | RebateActivityCacheSyncMqListenerImpl | 多倍返活动变更 | 刷新多倍返活动缓存 | mq.properties:116 |

## 发送的 MQ（本仓 → 下游）

| topic / MQ | 触发时机 | 消费方 | 开关/去重 | 来源 |
|-----------|---------|--------|----------|------|
| 财智对账 `financial_shoppingBeans_mq` | 退款逆向扣豆时，平台承担部分（**仅 POP 商品**） | 财智对账系统 | 受 isSendFinancialMqSwitch 开关控制 | RefundTaskWorkServiceImpl.java:554；DuccWorkerConfig.java:1007；arch-analysis §7,§4 SB-BR-21 |
| 风控监控 `ledger_monitor_result` | 返豆价值占实付金额比例超阈值（默认 3%） | 风控监控系统 | 超阈值触发报警并抛异常 | OrderTaskWorkServiceImpl.java:1297-1336；arch-analysis §4 SB-BR-17 |
| 多倍返消息（MqPopManager） | 多倍返活动相关 | 活动侧 | — | arch-analysis §7 |

## 定时 Job（worker，非 MQ）

> 计算与派发均有 DUCC 总开关 + 抽数限流锁（JIMDB 分布式锁防多机重复抽取）。[BR-SHOP-040]

| Job | 职责 | 总开关 | 来源 |
|-----|------|--------|------|
| 计算 Job（OrderTaskWorkServiceImpl） | 取订单完成任务 → 实返计算 → 落待发放任务 | getWorkShoppingCalcSwitch | OrderTaskWorkServiceImpl.java:280；DuccWorkerConfig.java:718 |
| 派发 Job（OrderJpeasTaskWorkServiceImpl） | 取待发放任务 → 调发放接口 → 写台账删任务 | getWorkShoppingSendSwitch | OrderJpeasTaskWorkServiceImpl.java:202 |
| 退款计算 Job（RefundTaskWorkServiceImpl） | 取退款任务 → 逆向扣豆计算 → 落扣豆任务 | getWorkRefundCalcSwitch | RefundTaskWorkServiceImpl.java:231；DuccWorkerConfig.java:615 |
| 守护 work / 缓存刷新 / 清理 Job（约 30 个辅助任务） | 失败兜底、缓存刷新、过期处理 | 各自开关 | arch-analysis §9（未逐一精读，识别职责） |

## 关联知识

- 接口契约 → api.md
- 业务规则（权威）→ business-rules.md（开关清单见各 BR）
- 数据模型 → data-model.md（任务表/台账表）
