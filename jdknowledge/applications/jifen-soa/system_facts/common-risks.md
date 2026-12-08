# jifen-soa common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `JingBeanRpcManagerServiceImpl.rollbackeBeans`：回滚必须带原交易维度，否则容易重复退豆或退错订单。
- `JingBeanQueryRpcServiceImpl.queryCommonPointsExpire`：普通豆与营销豆过期口径不同，PRD 需要写清是否合并展示。
- `BeanDeductionRuleQueryApiImpl.processRuleExpression`：规则表达式会做比例转换，展示或试算需求不能直接复用原始配置值。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。
## [TRD-批次3-jifen-soa]

- TRD-2025-Q2-14-B商场退款扣豆：固定锁等待会造成退款扣豆接口无效占用，应主动释放或缩短锁时间，并监控锁残留。
- TRD-2025-Q1-18-B商场闭店扣豆：签名字段与pin/accountNo不一致会造成验签失败或错扣账户，PRD需逐字段验收。
- TRD-2025-Q1-18-B商场闭店扣豆：`userVisibleInfo`文案属于用户可见资产解释，缺失会增加用户投诉和客服核账成本。
- TRD-2025-Q2-14-B商场退款扣豆：查询类接口虽天然幂等，但上游重试仍需保证同一业务流水不触发重复扣/退。
- TRD-2025-Q2-14-B商场退款扣豆：老“豌豆计算流程修改”方案被明确放弃，不能从该旧方案扩展未验证的计算规则。
- TRD-2025-Q2-14-B商场退款扣豆：限流和业务异常告警是上线必备，不能只依赖系统启动日志判断成功。

## [TRD-批次5-jifen-soa]

- TRD-2025-Q1-10洗豆若签名、业务ID或pin缺失，兑换状态查询和明细查询无法定位，容易造成应急排障断点。
- TRD-2025-Q2-7 plus过期通知方案一会在登录时查余额/查过期，3000w用户里少量过期会造成大量无效查询和性能浪费。
- TRD-2026-H2-4预警agent当前目标仓未定位`JingdouActivityDTO`等DTO，写PRD时应把接口契约标为待目标仓确认。

## [TRD-批次6-jifen-soa]

- `JsfRetryConfig.isRetryOpen`：跨机房重试由DUCC开关`isJsfRetryOpen`控制，开启后下游RPC网络抖动或容器故障可走重试；但写接口或不幂等下游不得默认接入，PRD需先确认幂等与重放边界(来源:TRD-2025-Q1-20-跨机房重试,代码已验证JsfRetryConfig.isRetryOpen/DuccConfig.isJsfRetryOpen)。
- TRD-2025-Q1-20跨机房重试自测要求通过lf/ht双consumer和DUCC开关观察日志；若风控查询超时后被固定返回校验通过，会留下潜在资损风险，PRD需把降级结果与真实风控结果区分(来源:TRD-2025-Q1-20-跨机房重试自测,业务描述未代码确认)。
- TRD-2025-Q1-21带量压测要求营销豆台账和京豆对外服务把数据库连接池改为dongdal、线程池改为dongThread；压测灰度不得只看服务启动，还需观察影子库、影子Jimdb和用户/豆池缓存是否隔离(来源:TRD-2025-Q1-21-带量压测,业务描述未代码确认)。
- TRD-2025-Q1-21带量压测配置列出24个写库和两套48个读库，并要求读库机房后缀在廊坊/汇天对调；PRD涉及压测链路时需写清读写库、影子库和机房后缀，避免压测流量打到生产读库(来源:TRD-2025-Q1-21-配置文件,业务描述未代码确认)。
- TRD-2025-Q2-24京豆系统DongBoot发布包含读/写等京豆对外服务应用，中间件升级不改变业务口径但会改变启动、配置和依赖风险；PRD不能把升级发布当成可忽略变更(来源:TRD-2025-Q2-24-dongboot发布,业务描述未代码确认)。
- TRD-2026-H1-18京豆对外服务升级DongBoot版本号涉及`ExchangeOrderLimitCacheCleanApi`、`order.next`、`page.never.expire.clean`等缓存/限制key清理接口；缓存清除需求需保留JSF注册、DUCC配置和回滚观察点(来源:TRD-2026-H1-18-对外服务DongBoot升级)。
