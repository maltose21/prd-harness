# marketingbeans common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `SingleMarketingConsumeRollbackNewServiceImpl.doMarketingRollbackConsumeTaskHandle`：异步回滚涉及任务状态和余额缓存，重复执行必须按任务幂等处理。
- `SingleMarketingConsumeRollbackNewServiceImpl.buildExpiredTransactionDetail`：过期豆回滚不能恢复为可用豆，需按过期明细处理。
- `ExpireNoticeTaskServiceImpl.executeTask`：短信提醒阈值写死在任务逻辑附近，PRD 改提醒口径需同步任务配置。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。
## [TRD-批次3-marketingbeans]

- TRD-2026-H2-18-退款退豆顺序优化：若只改Java页内排序而不改SQL，跨分页/多批binlake会破坏全局“有效期长先退”顺序。
- TRD-2026-H2-18-退款退豆顺序优化：`end_time`若存在空值，排序结果会不稳定；TRD声明线上无null，但编码/回归需用SQL核验。
- TRD-2026-H2-18-退款退豆顺序优化：不加灰度开关意味着无法按pin回滚，新旧在途任务需接受各自逻辑执行完成。
- TRD-2025-Q2-4-取消订单虚拟资产退回：逆向过期流水查询接口是查询能力，若被上游当成写操作补偿会造成账实不一致。
- TRD-2026-H1-7-回滚接口新架构：统计表唯一索引冲突会影响回滚统计落表，需在发布前压测并保留回滚镜像。
- TRD-2026-H2-21-逆向任务阻塞排查：当前导出正文混入无关推卡PRD，不能把该文件内容直接写入营销豆事实。

## [TRD-批次4-marketingbeans]

- TRD-2025-Q1-04风险：扣豆接口慢SQL排查需拆开“插入营销豆任务表”和“用户统计死锁”，把两者混为同一根因会误导治理动作。
- TRD-2025-Q2-28风险：回滚PLUS积分Q2多文档主题重叠，若不按问题数据/系分优先去重，会重复建设扣除、回滚和过期提速规则。
- TRD-2025-Q4风险：单库扣除异常中的非法balance哨兵是防并发回滚手段，人工修复时若清理成0或正常余额可能绕过保护。
- TRD-2026-H2-20风险：迁移多线程并发删除同一批明细会触发InnoDB死锁，通常可自愈但会拖慢迁移并造成告警噪音。
- TRD-2026-H2-20风险：手动后门endDbIndex不生效，若误以为区间迁移会导致放量覆盖不足。

## [TRD-批次5-marketingbeans]

- TRD-2025-Q1-26回滚接口若只依赖数据库唯一键兜底，并发请求会先进入写路径再报错，需前置分布式锁和幂等查询。
- TRD-2025-Q2-35按pin+statType+date等非唯一索引更新用户统计会产生间隙锁，不同积分类型并发时死锁概率上升。
- TRD-2026-H1-16营销豆work若数据库与缓存双写极端不一致，过期推送策略仍需用默认天数兜底并保留旧任务兼容。

## [TRD-批次6-marketingbeans]

- `ScheduledConfig.setTaskExecutors`：代码违约治理后定时任务使用`ThreadPoolTaskScheduler`自定义线程池，线程池大小和关闭等待时间需配置化；新增定时任务不能继续使用无界`Executors`模式(来源:TRD-2025-Q3-10-代码违约治理,代码已验证ScheduledConfig.setTaskExecutors)。
- `JingBeanDaoUmpAspect`：代码违约治理指出数据库操作异常曾出现“期望返回值不为void，实际结果为null”，DAO切面日志不应被误删；降噪或日志删除需求需保留DB异常定位能力(来源:TRD-2025-Q3-10-代码违约治理日志删除,代码已验证JingBeanDaoUmpAspect)。
- TRD-2025-Q1-21带量压测把营销豆台账数据库连接池改为dongdal、线程池改为dongThread；压测需求必须把影子库、影子Jimdb、豆池缓存和用户缓存作为隔离验收项(来源:TRD-2025-Q1-21-带量压测上线,业务描述未代码确认)。
- TRD-2026-H1-29 jimdb版本升级要求京豆台账和营销豆work从`1.0.8-HOTFIX-T1`升至`1.0.9-HOTFIX-T1`，并将Jimdb版本对齐到`2.3.3-BOOT-1`；升级期间需关注缓存读写兼容和回滚版本(来源:TRD-2026-H1-29-jimdb版本升级)。
- TRD-2026-H1-4蓝胖子下线清单显示京豆台账/营销豆work基础镜像从CentOS6/Tomcat老镜像迁到DongBoot镜像且分支需二次合并；镜像治理不能只看CR完成，还需确认worker分支合并和生产镜像一致(来源:TRD-2026-H1-4-蓝胖子下线清单)。
