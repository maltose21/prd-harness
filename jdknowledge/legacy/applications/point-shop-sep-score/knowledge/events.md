# point-shop-sep-score 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：arch-analysis §7（MQ 段）+ spring-config-jmq.xml + ScoreChangeConsumerHandler.java file:line 核对。

## 积分流水变更 MQ（核心异步记账）

| 维度 | 内容 | 来源 |
|------|------|------|
| Topic | `${score.change.topic}`（配置项占位，环境注入） | spring-config-jmq.xml:10-19 |
| 生产时机 | 积分发放/消费/回滚/冻结/解冻等产生流水时，由 messageProducer 发流水变更消息 | spring-config-jmq.xml:10-13 |
| 消费方 | 本仓 ScoreChangeConsumerHandler 监听 → 落 se_score_change 流水 + 更新计划统计表 | ScoreChangeConsumerHandler.java:73-129；BR-SEPSCORE-33 |
| 幂等 | 按流水 id 去重，保证消费幂等（重复投递不重复记账） | ScoreChangeConsumerHandler.java:73-99；BR-SEPSCORE-33 |
| 计划统计方向归类 | 发放/手动发放/消费回滚/冻结 → 计入"已发放"；消费/手动扣减/发放回滚/冻结回收 → 计入"已消费" | ScoreChangeConsumerHandler.java:110-123；BR-SEPSCORE-34 |

> 设计意图：流水落库异步化，主链路（发放/消费）只发消息不直接写流水库，降低主链路耗时；消费侧按 id 去重保证幂等。[BR-SEPSCORE-33]

## 旧表写入开关（消费侧分支）

- 消费 MQ 时是否额外写 se_score_user（用户积分关系旧表）由配置开关 `isSepScoreUseSeUserScoreTable` 控制，旧表待删、灰度关闭。[SepScoreConfig.java:198；ScoreChangeConsumerHandler.java:92]

## 无其他对外业务事件

- 本仓未发现面向外部业务方的领域事件 topic（如"发放成功通知""到期提醒"等对外广播）。冻结到期解冻由**定时任务**（UnfreezeScoreWorker）轮询触发，非 MQ 事件驱动。[BR-SEPSCORE-24；arch-analysis §3 能力7]
- 与京豆中台（jpos-jingbean）的交互为**同步 JSF 调用**（查月限额 / 查·编辑抵扣规则），非 MQ。[MonthlyQuotaUtil.java:38-88]
- 店铺积分实际加减为**同步 JSF 调用**下游 sep-shop，非 MQ。[BR-SEPSCORE-09]
