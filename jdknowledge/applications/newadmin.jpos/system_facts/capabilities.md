# newadmin.jpos capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/newadmin.jpos` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆活动与规则运营后台

- 业务说明：后台维护京豆活动、订单活动、规则项、过期规则和配置参数。
- upstream：
- 运营后台用户
- downstream：
- jifen-soa 活动/规则服务
- jingbean_erp 财务同步

### C2. 过期提醒配置管理

- 业务说明：校验并维护年底过期短信、日常过期 Push 等触达配置。
- upstream：
- 运营配置人员
- downstream：
- 消息/Push/SMS 发送链路


## 能力地图候选

- capability_name：京豆运营后台活动/规则/过期配置
- primary_repo：`newadmin.jpos`
- domain：`finance`
- source_facts：`applications/newadmin.jpos/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次4-newadmin.jpos]

- TRD-2025-Q1-06能力：活动/豆池创建页需要展示并提交四级成本归属，新老数据兼容验证通过后才能回滚或放量。
- TRD-2025-Q2-27能力：运营后台文件上传支持重复pin白名单式入口，上传、OSS落档、读取pin列表和规则保存必须串成同一业务链路。
- TRD-2026-H1-10能力：DMS查询入口合并历史分支后保留日常消息推送查询、年底消息推送查询和用户积分查询三类运营查询。
- TRD-2026-H1-21能力：活动创建支持选择MKT编号子任务、显示是否接入UMC和一二三级费效，并将选择结果传给后端持久化。
- TRD-2025-Q1-24能力：运营平台需接入权限管理系统和敏感API鉴权，长安任务单是治理入口而非业务审核替代品。
