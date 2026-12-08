# jd-sep capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jd-sep` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 积分商城老架构兑换服务

- 业务说明：提供兑换查询、提交分流、取消、活动商品和商家服务，是老链路入口。
- upstream：
- C 端/商家端/外部查询调用方
- fin-point-mall 新链路协作
- downstream：
- fin-point-mall
- point-shop-sep-score
- 库存/物流/优惠券/积分服务

### C2. 兑换限制与取消规则分流

- 业务说明：按新老开关、业务组和订单状态决定兑换限制与取消处理。
- upstream：
- 兑换提交/取消调用方
- downstream：
- fin-point-mall 新订单域
- 老 jd-sep 订单与库存处理


## 能力地图候选

- capability_name：积分商城老架构兑换/活动商品/积分操作
- primary_repo：`jd-sep`
- domain：`sep`
- source_facts：`applications/jd-sep/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md
## [TRD-批次1-jd-sep]

- TRD-2026-H1-1：提供活动商品批量提报、成本分摊字段落库、缓存同步和每日兑换时间段配置能力。
- TRD-2026-H1-5：提供sepsoa取消兑换任务编排，向fin-point-mall透传`rollbackType`并保存到taskData。
- TRD-2026-H1-19：提供积分商城client前端切量接口，按网关解析pin和DUCC比例返回命中结果。
- TRD-2026-H1-23：提供自动下架回调与日志监控承接，和fin-point-mall按发布顺序灰度。
- TRD-2025-Q3-17：提供ERP库存验资服务依赖配置与兑换前有货校验（代码已验证AreaValidateServiceImpl）。
- TRD-2025-Q2-21：提供PLUS大促活动商品动态定时新增库存/活动商品配置承接（代码已验证ActivityController.doBatchAddActivityWare）。
- TRD-2025-Q4-1_8plus：提供plus权益取消资格、车辆校验调整和plus券包是否可取消RPC替换的老商城适配能力。

## [TRD-批次5-jd-sep]

- TRD-2025-Q1-10洗豆链路要求jd-sep承接资产侧验资、扣积分、兑换异常补偿三段能力，输出给中台的不是单一“发豆”动作。
- TRD-2025-Q1-10挽单验资要求在兑换/挽单入口先确认用户积分余额和业务身份，验资失败不得继续发起京豆侧发放。
- TRD-2026-H2-14用户中心下线补充了按用户行为写入`se_customer`的幂等保护能力，MQ、SOA、Task三入口需共享同一业务去重口径。

## [TRD-批次6-jd-sep]

- TRD-2026-H1-13引凤京豆改造要求sep-soa/sep-client与fin-point-mall共同禁止引凤商品兑换；前端、老商城和新商城需保持同一“不可兑换”口径(来源:TRD-2026-H1-13-引凤京豆改造)。
- TRD-2026-H1-26积分商城DongBoot升级覆盖Client、Shop、man、Mq、Soa、Worker六类应用，并要求Client和Soa的兑换、取消兑换接入BizLog；兑换能力改动需同步检查BizLog是否覆盖新老商城转发(来源:TRD-2026-H1-26-积分商城DongBoot系分)。
- TRD-2026-H2-6 dongdal升级要求sepsoa接入dongdal数据源，并保留主数据源、sequenceDataSource、dwDataSource及必要从数据源；商城兑换链路数据库切换不能删除启动仍依赖的数据源(来源:TRD-2026-H2-6-dongdal升级设计)。

## [代码同步2026-12-08-jd-sep]

- [jd-sep-R042] `ExchangeOrderRecoveryController`：管理端新增积压 Saga 查询与单事务手动恢复代理：查询默认 10 条、最大 50 条，支持积压分钟数/事务类型/兑换单及游标；恢复只传 txId 给 fin-point-mall，jd-sep 不实现恢复策略。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-man/src/main/java/com/jd/sep/man/api/controller/pointmall/ExchangeOrderRecoveryController.java:61#ExchangeOrderRecoveryController,last_verified:2026-12-08)。
