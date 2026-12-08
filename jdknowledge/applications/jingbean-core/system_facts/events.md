# jingbean-core events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- MarketMqService/JingBeanCoreMqService 显示核心仓消费或处理市场/京豆消息。

## 发送/后续触发

- JingBeanCoreMqServiceImpl 具备发送/处理核心消息的实现痕迹。
## [TRD-批次3-jingbean-core]

- TRD-2026-H2-12-扣豆空回滚：prepare/rollback不是普通MQ事件，但应按TCC两阶段事件看待，同一`txId`的先后顺序决定是否写空回滚标记。
- TRD-2026-H2-8-core回滚故障复盘：统一支付申请回滚时若扣豆事务未提交，应返回“当前不可回滚/可重试”类结果，由上游重试驱动最终状态。
- TRD-2026-H1-7-回滚接口新架构：回滚新方法需要配置调用量、成功率、耗时和错误日志监控，关键日志包含`JingBeanJsfFacadeImpl.rollbackBeans error,pin=`。
- TRD-2025-Q4-抵扣问题修复：抵扣计算与拆分链路的监控关注`sdk.monitor.beanDeductionRuleService.deductionRuleCalcAndSplit`，发布后需核对调用成功率。
- TRD-2026-H1-31-优惠券风控上线：优惠券风控接入本身不新增本仓MQ，但会改变失败前置拦截和后续回滚任务触发概率。
- TRD-2025-Q3-2-挽单改单上线：挽单/修改订单场景未新增本仓MQ，PRD应把异步补偿写为外部链路而非本仓事件承诺。

## [TRD-批次5-jingbean-core]

- TRD-2026-H1-12过期退消息流程为扫描过期未消费订单、组装MQ、监听消费、校验原单、更新订单状态、写过期退记录并发通知。
- TRD-2026-H1-12订单取消流程中节点3回滚积分、节点4回滚资格、节点5回滚库存均应支持重复调用。
- TRD-2025-Q1-10兑换失败应急事件需先查询失败清单，再决定转失败、回滚积分或回滚京豆。
