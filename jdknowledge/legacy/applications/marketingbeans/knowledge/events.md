# marketingbeans 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：core/balance.md（BR-BAL-013）+ core/income.md（BR-INC-006/010/012）+ core/consume.md（BR-CSM-012）+ architecture.md 数据流。

## 即将过期提醒 MQ（BR-BAL-013）

- 统计未来 N 天（N 默认 7；优先级=入参 > max(jimdb expireDayMaxKey hash 最大值, 应用配置) > 应用配置默认 7）内过期营销豆总额。
- 达到配置阈值（expireNoticeTaskConfig.expireNum，默认 1000）时发送 MQ 通知。
- **topic 由 spring.oms.producer.expireMarketingBeanNoticeTopic 配置项决定（非硬编码）**，由下游消费处理短信提醒。
- **同一 pin 当天只触发一次（jimdb NX 锁约 22-24h TTL 去重）**。ExpireNoticeTaskServiceImpl:109-159

## 豆池比对 MQ（BR-INC-006/010）

- 失败路径触发：①decRt<0（超发）→ incrby 加回 + 发豆池比对 MQ + 拒绝(EXCEED_POOL_BALANCE)；②decRt==null（缓存操作异常）→ 不加回 + 发 MQ + 拒绝(DECR_POOL_BALANCE_CACHE_ERROR)。
- **同一 businessId 10 秒内只发一次（Redis TTL 去重）**。IncomeServiceImpl:476-510

## DB 分片升级补偿 MQ（BR-INC-012）

- 全局开关 `isUpdateDb` 打开 + 用户 pin hash 落升级中 DB 分片（或白名单）时，发 `compensateSendBean` MQ 代替实际写库、立即返回成功。
- 发 MQ 异常则回滚豆池缓存返回系统异常。此分支完全绕过正常发放事务。IncomeServiceImpl:112-153

## 退豆风控监控 MQ（BR-CSM-012）

- 独立监控信号：仅异步路径**首次执行时**发送、正常/超发均发（超发标记异常）、受开关 isSendRiskMonitorMqStop 控制；同步路径不发。
- 代码落点（三个异步 worker）：SingleChargeBackTaskNewServiceImpl:366-380/548-607、SingleChargeBackTaskServiceImpl:159-181、SingleRefundTaskNewServiceImpl:293-303。

## 财务台账 MQ（接收侧/语义）

- 发放成功后财务台账 MQ 的触发判定在 jifen-soa 侧（BR-INC-010，受 isAccountIsStop/isAccountMqIsStop 控制，可降级直接落库不发 MQ）；marketingbeans 作为台账落库方承接。详见 jifen-soa/events.md。

## jifen-soa → marketingbeans 台账同步（口径差异，待裁决）

> architecture.md 数据流列将以下同步标为 **MQ**；core/balance.md BR-BAL-004 + code-context/balance.md 明确为 **JSF 直接调用（非 MQ 同步，共用同库）**。两口径均如实保留，Core 优先原则下倾向 JSF 直调，待 review/PM 裁决。

| 调用方(jifen-soa) | 被调方(marketingbeans) | architecture 标注 | 场景 |
|-----------------|---------------------|------|------|
| IncomeJfDomainServiceImpl | MarketingUpdateService | MQ | 发放后台账同步 |
| ConsumeJfDomainServiceImpl | MarketingUpdateService | MQ | 消费后台账同步 |
| ExpireJfDomainServiceImpl | MarketingBeansExpireSevice | MQ | 过期台账同步 |
| RollbackJfDomainServiceImpl | RollBackService | MQ | 回滚台账同步 |

architecture.md「系统间调用关系」图注：jifen-soa → marketingbeans 标注为「MQ 消息」。

## 负账户抵扣任务（内部异步，BR-BAL-014）

- 营销豆发放/回滚事务内插入抵扣任务(DeductionTask)，由 SingleDetectServiceImpl 异步消费、消费对应营销豆批次偿还负账户。IncomeServiceImpl:230-234；SingleDetectServiceImpl:57-80。（任务队列机制，非对外 MQ topic。）
