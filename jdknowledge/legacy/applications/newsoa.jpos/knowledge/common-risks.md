# newsoa.jpos 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：docs/training/arch-analysis/08-newsoa_jpos.md §6 配置开关/降级 + §9 覆盖范围 + BR 中的非对称/边界 + 源码核对。
> 本仓为 worker，风险集中在"任务编排幂等/补偿、提醒触达可靠性、统计口径、配置降级"。

## 关键架构事实（部署相关）

- **同源码仓、不同部署**：本仓（job=points-admin-job）与 jpos-web 管理后台共享 service/dao/domain/hbase/common。引用 service 层类时须注意"是否本仓 job 触发"——MQ Listener 在 job 部署的 spring-config-mq.xml 中多被注释，消息由 web 端或独立消费方写入任务表，本仓只轮询任务表。误判"某 Listener 在本仓运行"是常见坑。
- **强跨域枢纽但非余额真相源**：发放/扣减/回滚真实记账在京豆财务（marketingbeans 统一台账），本仓台账是运营统计副本。涉及余额/有效期口径时不应以本仓台账为准。

## 已知风险点（来自业务规则）

- **回滚补偿 job 已注释停用**：扣豆回滚 MQ Listener 在 job 部署整段注释（spring-config-mq.xml:87-90），同名的平行定时任务 RollbackJpeasTaskJob 亦整段注释（spring-config-job.xml:392-407），二者均停用。若依赖本仓做回滚补偿会落空——回滚落账实际在财务侧。[BR-JOB-47]
- **取不到用户信息视为"发送成功"**：过期短信取不到用户手机号/用户信息时，按"发送成功"处理（删任务、不阻塞、不重试）。即"静默不发"，监控上看不出漏发。[BR-JOB-39]
- **AI 外呼无兜底策略**：标签服务降级（entityLabelServiceDegrade 开）时，Push/短信走兜底，但 **AI 外呼直接不推**（无兜底）。降级期间 AI 渠道触达为 0。[BR-JOB-37]
- **过期提醒三渠道强依赖链**：短信依赖当天 Push 已推成功（pushAndSmsSynSwitch 开时）。Push 失败/未推 → 短信删记录不发。链路前段故障会连带后段静默。[BR-JOB-36]
- **总台账超额停活动依赖财务豆池实时余额**：一级用活动收支汇总判超额，二级才查财务豆池实时余额定夺（防中间件统计误差）。中间件误差期可能误判，靠二级校验+"总量−豆池余额"修正兜底。[BR-JOB-26]
- **停活动预警 1 秒去重 + POP/供应商豁免**：同活动 1 秒内只发一次预警；POP(10117)/供应商(10152)/已停活动不发预警。高频超额或被豁免类目的停活动可能预警缺失。[BR-JOB-27]
- **发放数量超额时整批停活动**：发放执行前发现已支出>发放总量，立即停活动+停规则并放弃本次发放（定向不校验超额）。临界点的并发任务可能在停活动瞬间出现少量已发/已停不一致。[BR-JOB-23]
- **营销豆判定置信度中**：营销豆判定依赖"活动关联豆池+业务号匹配 或 业务号被标记转营销(SwitchTool)"，SwitchTool 外部逻辑未深入；收支分桶统计(营销/普通)可能受其影响。[BR-JOB-29，置信度中]
- **当月统计跨月边界**：当月收支统计取"昨天"所在年月规避跨月边界；该口径正确性依赖任务在凌晨1点准时执行，延迟到次月可能错月。[BR-JOB-45，置信度中]
- **财务明细锁计数>20 强制释放防死锁**：同 pin 串行处理，锁计数超 20 强制释放。极端积压下强制释放可能造成同 pin 并发处理窗口。[BR-JOB-31]

## 配置开关/降级清单（运维需知）

DUCC（DuccConfig.java）：
| 开关 | 默认 | 作用 | 来源 |
|------|------|------|------|
| statusDaemonSwitch | 开 | 状态守护任务总开关 | DuccConfig.java:79-80 |
| calculatorSwitch | 开 | 未执行任务计数任务总开关 | DuccConfig.java:85-86 |
| clearNoticeIsStop | 关 | 过期日志清理暂停开关 | DuccConfig.java:67-68 |
| pushAndSmsSynSwitch | 开 | Push 成功才放行短信的同步开关 | DuccConfig.java:103-104 |
| entityLabelServiceDegrade | 关 | 经海路标签服务降级：开则推送/短信走兜底、AI 外呼不推 | DuccConfig.java:115-116；ExpireNoticeConfigServiceImpl.java:84-87 |
| expireDayNum / rateLimiterNum / pushCycleDays / smsCycleDays / appPushStartTime / appPushEndTime / clearNoticeLogDayAgo | 7 / 1000 / 7 / 7 / 10:30 / 12:30 / 30 | 过期提醒统计天数、限速、推送周期、推送时段、日志保留天数 | DuccConfig.java:33-110 |

XML（XmlConfig，经 XmlConfigUtil 读取）：
| 开关 | 作用 | 来源 |
|------|------|------|
| pushMessageJobIsStop | 每日动账推送停用开关 | PushMessageJobImpl.java:118-121 |
| checkIncomeExpendWarnIsStop | 收支风控预警停用开关 | FinanceDetailMessageJobImpl.java:278-279 |
| useAlibabaJSON | 回滚消息 JSON 解析库切换 | RollbackListener.java:44-48 |

数据库 Configuration 表（运营配置）：动账收入/支出阈值、文案、落地页 URL（PushMessageJobImpl.java:128-155）；过期推送模板 EXPIRE_NOTICE_PUSH_KEY_1~5、短信阈值与模板（ExpireNoticeConfigServiceImpl.java:55-64）。

## 覆盖与未深入项（来自分析自报 §9）

- **已读全文**：job 模块 3 个调度 XML + mq 配置；service/task 全部核心实现类；common 的 DuccConfig 全文。
- **未读细节**：dao 模块 SQL 映射、manager 薄封装、domain 实体逐字段、hbase 客户端实现、jposexpire 的 JposExpireCalculateService 具体算法（仅读调度入口）、各 HBase 台账 builder 子类（只读基类调度逻辑）。
- **跳过**：exchange 兑换业务（非 job 核心）、单元测试、被注释的 MQ Listener 运行细节。
- **置信度**：整体 high；营销豆判定(BR-JOB-29)与当月统计边界(BR-JOB-45)标中。

## 历史坑与已排除方案

- [待PM/研发补充]
