# pop-bean-man capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/pop-bean-man` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 商家京豆接口授权管理

- 业务说明：管理 POP 商家京豆接口申请、授权、更新、停用及调用限制。
- upstream：
- POP 运营后台用户
- 商家京豆接入申请方
- downstream：
- pop-bean 商家京豆服务
- 配置中心/缓存

### C2. 商家京豆后台任务补偿

- 业务说明：提供补偿京豆任务和后台执行机器校验。
- upstream：
- 运营后台/定时任务
- downstream：
- pop-bean 消息与任务表


## 能力地图候选

- capability_name：POP 商家京豆管理后台与接口授权
- primary_repo：`pop-bean-man`
- domain：`finance`
- source_facts：`applications/pop-bean-man/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次4-pop-bean-man]

- TRD-2025-其他-pop切ducc能力：管理端承接DUCC配置检查、切换开关观察和灰度验证记录。
- TRD-2025-其他-pop大表治理能力：管理端承接计划、流水清理和统计源切换的人工操作入口。
- TRD-2025-其他-pop监控治理能力：管理端承接监控项查看、MQ状态查看和告警处置辅助。
- TRD-2026-H2-14能力：管理端承接用户中心下线影响登记，帮助运营确认哪些POP功能仍依赖老用户信息。
- TRD-批次4能力：管理端不直接发豆入账，涉及资金变更需回到pop-bean核心链路或服务接口确认。
