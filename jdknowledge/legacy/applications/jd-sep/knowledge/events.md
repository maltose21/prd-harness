# jd-sep 事件契约（events / 异步机制）

> 单应用异步机制事实层。来源：16-jd_sep.md §2/§7 任务调度段 + jd-sep 源码确认。

## 京豆链路：内部任务表 + Worker 扫描（非 MQ）

**京豆四大操作（查/扣/发/回滚）本身是同步 JSF 调用；其异步解耦走内部任务表 + Worker 定时扫描，不走 MQ。** 这是 SEP 京豆链路的关键事实——发豆/回滚的"事件"是任务表里的一条任务记录，由 Worker 轮询驱动，而非消息队列。[16-jd_sep.md §7 调用方式]

| 任务（京豆相关） | 任务类型码 | Handler | 触发时机 | 失败重试阈值 |
|------|------|------|------|------|
| 京豆发豆任务 SEND_JING_BEAN | 22 | sendJingBeanHandler | 用户兑换"京豆"商品(ware=18) | 4 |
| 积分回滚任务 SCORE_ROLLBACK | 10 | （ScoreRollBackHandler） | 兑换失败/取消且店铺"扣减积分"开 | — |
| 处理兑换结果 DEAL_EXCHANGE_RESULT | 5 | — | 兑换执行结果落地 | — |
| 库存回滚 STOCK_ROLLBACK | 3 | — | 兑换失败需回退库存 | — |

[TaskTypeEnum.java:14-170,116；SendJingBeanWorker（web-worker 定时扫描 SEND_JING_BEAN 任务）]

> **发豆失败的事件传播**：发豆接口失败时任务仍标记 SUCCESS（不阻塞队列），但落一条"兑换失败结果"任务（PRODUCE_FAILED + 原因码 FAIL_SEND_JING_BEAN），由该结果任务驱动后续库存/积分回滚。失败传播靠任务链，非 MQ。[SendJingBeanHandler.java:74-82,91-112]

## 测试环境任务立即派发

测试环境（isDevelopmentEnvironment + isGetOutInterfaceDataFromDucc）下发豆等任务立即派发，不等 Worker 扫描周期。[SendJingBeanHandler.java:107-111]

## JMQ（非京豆链路，仅标注）

SEP 整体存在 JMQ 用于跨系统通知（兑换结果/用户行为/库存同步等），但**京豆发豆/回滚不经此 MQ**。京豆消费方视角下无独立的"京豆 MQ 事件契约"需对外暴露。[16-jd_sep.md §7；jd-sep-web-mq 模块——京豆流程走 task 不走 MQ，分析时已跳过]

## 小结

- **京豆消费方无 MQ 事件契约**：京豆查/扣/发/回滚均为同步 JSF；异步部分（发豆/回滚）走内部任务表 + Worker，不发 MQ。
- 若下游/上游期望以 MQ 形式订阅 SEP 的京豆动作，当前架构不提供——需通过任务表状态或兑换结果回调获取。
