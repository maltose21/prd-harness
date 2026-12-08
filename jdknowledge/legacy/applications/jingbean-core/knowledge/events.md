# jingbean-core 事件契约（events）

> 单应用 MQ/事件事实层。来源：MarketMqServiceImpl（JMQ producer）+ RefundTaskServiceImpl 触发点。
> 技术标识符仅供内部验证。

## 发送的 MQ 消息（producer：`marketingbeans`）

jingbean-core 通过 JMQ producer（`@JmqProducer(name = "marketingbeans")`，注意 producer 名复用 marketingbeans）发送三类消息，统一经 `mqExecutor` 线程池异步发送，失败最多重试 5 次（`MAX_ERROR_TRIES=5`）。[MarketMqServiceImpl:23-110]

| 消息 | topic 来源 | 触发时机 | 消息体 | 消费方 | 来源 |
|------|-----------|---------|--------|--------|------|
| 退款结果消息 | `constantsConfig.getRefundTopic()` | 营销豆退款任务处理完成（成功/超发/异常/降级/全过期等终态） | RefundTaskMqResult（pin/交易号/子单号/请求号/实退总额/过期额/结果码） | 退款发起方（聚宝盆/统一支付退款侧） | MarketMqServiceImpl:89-109, RefundTaskServiceImpl:184/216/240/290/308 |
| 风险监控消息 | `constantsConfig.getRiskMonitorTopic()` | 退款任务计算出"请求退还数 > 还需退还数"（超发风险）时，向财务台账监控上报 | LedgerMonitorResult（来源=京豆/业务流=退款/场景/金额差/风险级别/责任人等） | 财务台账监控（LedgerMonitor） | MarketMqServiceImpl:41-61, RefundTaskServiceImpl:878-937 |
| 豆池比对消息 | `constantsConfig.getPoolCompareTopic()` | 豆池余额比对场景（按 businessId 触发，10s 维度去重在消费侧 marketingbeans） | {businessId} | marketingbeans（豆池超发比对） | MarketMqServiceImpl:64-86 |

> 退款结果消息以子单号作为消息 key（顺序/分区键）；风险监控消息无 key。

## 消息发送关键行为

- **退款结果消息的多终态覆盖**：退款任务在每个终态都发消息——
  - 超发拒绝：`RESPONSE_CODE_MAXIMUM_NUMBER_EXCEEDED` + 删任务。[RefundTaskServiceImpl:182-187]
  - 降级开关开 / 无原流水：`defaultProcess` 按真实退回数发豆后发消息。[RefundTaskServiceImpl:234-247]
  - 正常分批最后一次：`lastIncomeRefundProcess` 计算实退-过期后发消息。[RefundTaskServiceImpl:280-312]
  - 系统异常：catch 中发 `RESPONSE_CODE_SERVER_EXCEPTION` 消息（不删任务，可重试）。[RefundTaskServiceImpl:213-217]
- **风险监控为辅助步骤**：受 DUCC 开关 `isSendRiskMonitorMqStop` 控制；仅在首次退还（chargeAmount+expiredAmount=0）时发送；正常无超发也发 NORMAL，超发发 ABNORMAL。[RefundTaskServiceImpl:878-893]

## 消费的 MQ 消息

- **营销豆退款任务（refundTaskHandle）**：本仓 `JingBeanWorkFacade.refundTaskHandle` 作为退款逆向任务的处理入口，由外部调度（MQ 消费侧 / job）驱动，逐条处理 refund_task 表任务。本仓 api 仅暴露处理方法，未含 MQ 消费监听器定义（监听在调用方/job 层）。[JingBeanWorkFacadeImpl:21-24]

## 失活/占位

- `JingBeanCoreMqServiceImpl`（独立 producer `jingBeanCore` 发退款消息）**整个类被注释失活**，当前退款消息统一走 `MarketMqServiceImpl`（producer=marketingbeans）。[JingBeanCoreMqServiceImpl.java:1-60 全注释]

## 说明

- jingbean-core **不通过 MQ 同步京豆台账**——扣豆/回滚/退豆在统一支付 TCC 链路下直接读写共享分库分表（同库强一致），不存在"发放后台账 MQ 同步"。这与 _overview.md 中 jifen-soa→marketingbeans 的 MQ/JSF 口径差异是不同链路：jingbean-core 是统一支付新链路（直连同库），_overview 描述的是 jifen-soa 老链路。
