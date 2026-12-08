# jifen-soa 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：code-context/income.md MQ 段 + core/income.md BR-INC-010/012 + architecture.md 数据流。

## 发放相关三类 MQ（触发点不同，BR-INC-010）

| MQ | 触发时机 | 开关/去重 | 来源 |
|----|---------|----------|------|
| 财务台账 MQ | 发放**成功后**近似每笔 | 受 isAccountIsStop / isAccountMqIsStop 开关控制，可降级为直接落库不发 MQ；已确认在 JingBeanCommonRpcService 路径经 JingBeanRpcManagerServiceImpl 触发 | BR-INC-010 |
| 消息精灵 | 独立定时任务 AwardMessageJob 轮询 | 仅命中 secondBusinessId 白名单活动异步推送 | BR-INC-010 |
| 豆池比对 MQ | 超发/缓存扣减异常等**失败路径**触发（非成功后） | 同一 businessId 10 秒内只发一次（Redis TTL 去重） | BR-INC-010, BR-INC-006 |

## DB 分片升级补偿 MQ（BR-INC-012）

- 全局开关 `isUpdateDb` 打开 + 用户 pin hash 落在升级中 DB 分片（或白名单）时，发 `compensateSendBean` MQ 代替实际写库、立即返回成功。
- 发 MQ 异常则回滚豆池缓存返回系统异常。此分支完全绕过正常发放事务。[IncomeServiceImpl:112-153 —— 注：代码位于 marketingbeans，但触发语义属发放主链；台账侧落点见 marketingbeans/events.md]

## jifen-soa → marketingbeans 台账同步

> ⚠️ 此处存在 architecture.md 与 core/balance.md 的口径差异，两者均如实保留供 review 裁决：
> - architecture.md（数据流/接口清单）记为 **MQ 消息**：IncomeJfDomainServiceImpl→MarketingUpdateService（发放后台账同步）、ConsumeJfDomainServiceImpl→MarketingUpdateService（消费后）、ExpireJfDomainServiceImpl→MarketingBeansExpireSevice（过期后）、RollbackJfDomainServiceImpl→RollBackService（回滚后），方式列标 "MQ"。
> - core/balance.md BR-BAL-004 + code-context/balance.md 记为 **JSF 直接调用（非 MQ 同步）**："jifen-soa 和 marketingbeans 共用同一套数据库，通过 JSF 直接调用（非 MQ 同步）"。
>
> 结论待 review/PM 裁决以哪方为准（Core 优先原则下倾向 JSF 直调）。本文件保留 architecture.md 的 MQ 映射作为事件契约候选项。

| 调用方(jifen-soa) | 被调方(marketingbeans) | architecture 标注方式 | 场景 |
|-----------------|---------------------|------|------|
| IncomeJfDomainServiceImpl | MarketingUpdateService | MQ | 发放后台账同步 |
| ConsumeJfDomainServiceImpl | MarketingUpdateService | MQ | 消费后台账同步 |
| ExpireJfDomainServiceImpl | MarketingBeansExpireSevice | MQ | 过期台账同步 |
| RollbackJfDomainServiceImpl | RollBackService | MQ | 回滚台账同步 |

## 即将过期提醒 MQ（编排侧）

- 过期编排由 jifen-soa-job + JingBeanExpireGeneralServiceImpl 触发；营销豆"即将过期提醒"的 MQ 发送（topic 由 spring.oms.producer.expireMarketingBeanNoticeTopic 配置）实际落点在 marketingbeans 的 ExpireNoticeTaskServiceImpl（见 BR-BAL-013，归 marketingbeans/events.md）。jifen-soa 侧负责过期任务编排与普通豆 FIFO 聚合计算。

## 退豆风控监控 MQ（编排侧）

- 退豆（reverseChargeback）风控监控 MQ 是独立监控信号，代码落点在 marketingbeans 三个异步 worker（见 BR-CSM-012，归 marketingbeans/events.md）。jifen-soa 不直接发此 MQ。
