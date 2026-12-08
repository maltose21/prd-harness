# jingbean_erp 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：docs/training/arch-analysis/07-jingbean_erp.md（§7 中间件）+ 源码核实。

## 余额比对 MQ（poolCompareTopic，BR-BGT-014）

| 维度 | 内容 |
|------|------|
| Topic | `spring.oms.poolCompareTopic`（DUCC 配置） |
| 触发时机 | 豆池**创建 / 额度追加 / 调拨**成功后，异步发出（用于豆池余额比对核对） |
| 发送方式 | 异步线程池 `mqExecutor`，最多重试 **5 次** |
| 消费方 | 余额比对/核对服务（外部消费，本仓只生产） |
| 证据 | `JingbeanServiceImpl.java:200-201,451,764-766,826-851`；Topic 配置 `JingbeanServiceImpl.java:63-64` |

> 与 jifen-soa 的"豆池比对 MQ"是不同实体：jifen-soa 侧在**失败路径**（超发/缓存扣减异常）触发同 businessId 10 秒去重（见 jifen-soa BR-INC-006/010）；本仓在**写操作成功后**触发，用途为余额比对核对。两者均围绕"豆池余额一致性"，落点不同。

## 咚咚消息推送（GrantService，主动报警链路）

| 维度 | 内容 |
|------|------|
| 触发时机 | 主动阈值报警（ActivityAlarmService）命中进行中活动后，向申请人+关注人+管理员推送提醒 |
| 通道 | 咚咚开放网关 `GrantService`（`com.jd.dd.open.gw.api`，alias `ee_test`），与邮件并行 |
| 消费方 | 咚咚（外部推送） |
| 证据 | `ActivityAlarmServiceImpl.java:49-128`；`spring-config-jsf.xml:80-83` |

> 注：主动报警的主体通道是邮件 + 咚咚提醒（非 MQ topic 形式，属对外 RPC 推送）；定时阈值报警（BusinessAccountAlarm）走邮件/短信，见 data-model.md 报警类型。

## 定时任务（非 MQ 事件，附记）

| 任务 | 框架 | 作用 | 开关/周期 | 证据 |
|------|------|------|----------|------|
| businessAccountAlarm | CW-Worker | 轮询余额低于阈值的活动池发报警 | — | `spring-cw-work.xml:25-45` |
| clearTranDetail | Quartz | 交易明细清理 | `clear.tranDetail.quartz.autoStartup` / `cronExpression` 可配 | `spring-worker.xml:13-41` |
| umpRgy | CW-Worker | UMP 健康上报 | — | `spring-cw-work.xml:25-45` |

> 本仓**无独立对外业务事件 topic**（除余额比对 MQ）；台账/交易类事件落点在 jifen-soa / marketingbeans，本仓不直接生产。
