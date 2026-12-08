# pop-bean capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/pop-bean` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. POP 商家京豆消费网关

- 业务说明：承接 POP 业务发豆/消费/回收计划和商家账户处理。
- upstream：
- POP 商家营销业务
- pop-bean-man 管理配置
- downstream：
- jifen-soa 京豆服务
- JMQ 消息
- MySQL/任务表

### C2. 商家京豆日统计与补偿

- 业务说明：按日生成商家京豆消耗、回收数据，并提供过期明细清理与指定日期重刷。
- upstream：
- 报表/运营核对任务
- downstream：
- 商家京豆流水与计划表


## 能力地图候选

- capability_name：POP 商家京豆发放消费与计划任务
- primary_repo：`pop-bean`
- domain：`finance`
- source_facts：`applications/pop-bean/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次4-pop-bean]

- TRD-2025-其他-pop切ducc能力：POP核心服务接入DUCC并支持随时切换两种配置中间件，配置空间为pop-bean。
- TRD-2025-其他-pop大表治理能力：POP核心支持历史ES流水和历史DB流水分开清理，并分别告警。
- TRD-2025-其他-pop大表治理能力：发豆数统计可按计划在ES与数据库间切换，便于大表治理期间降压。
- TRD-2025-其他-pop监控治理能力：核心发豆链路具备MQ失败、重试失败、余额回滚三类业务告警。
- TRD-2026-H2-14能力：用户中心下线期间POP核心需盘点用户信息/风控依赖，避免老用户中心接口继续被核心链路调用。
