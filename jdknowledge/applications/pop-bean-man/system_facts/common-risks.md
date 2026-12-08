# pop-bean-man common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `BeanInterfaceApplicationServiceImpl.physicalDel`：存在物理删除能力，误操作会丢失申请记录。
- `TaskAspect.checkTaskIp`：任务机器配置错误会导致补偿任务不执行。
- `JsfServerCallLimitService.addCallLimitPropertyForAppName`：调用限流按应用配置，新增调用方要同步限流项。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次4-pop-bean-man]

- TRD-2025-其他-pop切ducc风险：管理端显示的DUCC值若与核心服务实际读取不一致，会让运营误判切换成功。
- TRD-2025-其他-pop大表治理风险：只在管理端触发清理而未核对核心告警，会遗漏ES/DB单侧失败。
- TRD-2025-其他-pop监控治理风险：监控治理若只补页面入口、不落报警责任人，会让MQ失败和余额回滚无人接手。
- TRD-2026-H2-14风险：用户中心下线改造若未在管理端保留核验记录，后续故障难以追踪责任链。
- TRD-批次4风险：管理端操作入口不能替代核心服务幂等校验，PRD不能把人工重试写成安全补偿。
