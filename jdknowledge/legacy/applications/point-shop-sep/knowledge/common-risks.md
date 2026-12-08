# point-shop-sep 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：docs/training/arch-analysis/23-point_shop_sep.md §4/§5/§6/§9（从 BR 推导的风险点 + 配置/边界）。
> 历史坑/PM 决策背景标"待沉淀"。

## 关键历史决策 / 演进

- **新旧两套积分适配体系并存**：新版 `api.score.supplier`（ScoreSupplier 5 类：HTTP/JSF/POINTS/CRM/WANJIA）已取代旧版 `service.supplier`（Http/Jsf/ScoreConsoleSupplier，@Deprecated）。新版用业务 uuid 作幂等 sn，旧版幂等性弱。[ScoreSupplierEnum.java:14-19；arch-analysis §9]
- **京豆 JSF 多别名收敛中**：兑鸥/伊藤/青绿/商业版/统一版多套别名，目标收敛到"商业版+统一版"两套（jsf-consumer.xml:27 注释）。当前仍多别名并存。[jsf-consumer.xml:7-46]
- **多版本部署形态**：打包 profile 含 local-saas（默认）/local-deploy（独立部署）/local-jingdui（京兑内部版）/env，印证积分商城/京兑多版本部署。[pom.xml:297-329]
- **UUID 防重待加唯一索引**：通兑入口 UUID 防重当前为"查询防重"（先查通兑单是否存在），代码注释标 TODO 待加 DB 唯一索引；高并发下查询防重存在窗口期重复风险。[ScoreExchangeProviderServiceImpl.java:109-113；BR-PSS-09] ⚠️ 待沉淀（是否已补索引需 review）

## 已知风险点（来自业务规则）

- **通兑回滚失败需人工介入**：集团加积分失败触发回滚事业群扣减，若回滚也失败→FAIL_ROLLBACK(5)"事业群已扣减,集团未加入"。此为资金不一致终态，必须人工补偿。回滚成功判定为"返回非空且 data<1"，判定口径特殊（data≥1 即视为失败）。[BR-PSS-05/06；ScoreExchangeManagerImpl.java:240-263]
- **汇率非整除直接抛错不舍入**：通兑汇率换算（集团=事业群×汇率）出现小数即抛"未整除"异常终止，不做任何舍入。汇率配置（"a:b"格式）与兑换分值组合不当会导致通兑整批失败。[BR-PSS-03；ScoreExchangeManagerImpl.java:352-361]
- **老版 HTTP 适配幂等性弱**：JingBeanAdapterImpl（@Deprecated）的京豆 sn=pin_时间戳，非业务唯一号，重复调用幂等保护弱。仅供老版普通豆直连，应优先用新版 ScoreSupplier。[BR-PSS-33；JingBeanAdapterImpl.java:200]
- **疑似单延迟到账依赖定时任务**：风控 SUSPECTED 的疑似单延迟 1 天由定时任务补兑（非 MQ）；任务异常/积压会导致用户通兑延迟到账甚至漏处理。[BR-PSS-08；ScoreExchangeServiceImpl.java:180-196] ⚠️ 待沉淀（任务监控/重试机制需 review）
- **风控为 null 与 RISK 同等拒绝**：风控服务返回 null（如不可用）与明确 RISK 都建风险单不执行通兑（与发放侧"风控异常放行"相反，本仓是"风控异常拒绝"）。风控服务不可用会阻断全部通兑。[BR-PSS-07；ScoreExchangeServiceImpl.java:110-132]
- **部分回滚白名单硬编码租户组**：部分回滚仅对 businessGroup=2008（小理ERP自研购物送积分）生效，其余全量回滚。新增需"部分退积分"场景需改配置。[BR-PSS-14；application.properties:52]
- **DUCC 多租户路由配置匹配多条即报错**：京豆 Facade 按 pointsType+site+businessGroup/tenantId 联合唯一匹配 DUCC 配置，配置重复（匹配多于一条）直接抛配置错误，运行时配置变更需保证联合唯一。[BR-PSS-22；PointsBeanFactory.java:92-113]
- **冻结流水分页上限来自注释非强校验**：冻结流水分页 size 上限 20 来自代码注释（京豆中台限制），非本仓强校验代码，超限行为依赖中台。[BR-PSS-29，medium；JpointsFrozenSupplier.java:99-100]

## 影响面（跨系统依赖）

本仓作为京豆下游消费方，对京豆中台强依赖：
- **京豆中台不可用**：增/减/查/回滚/建池全部失败 → 通兑、查询、回收均阻断。京豆增减查 JSF timeout=1000 retries=0（不重试），过期/冻结 timeout=5000，check=false（启动不校验依赖）。[jsf-consumer.xml:30-72]
- **修改 PointsScoreSupplier 影响**：所有经新版 ScoreSupplierService 的 POINTS 渠道操作（通兑扣加、回滚、查询、建池）；以及经它的兑鸥对外通兑、积分商城内部通兑。
- **修改通兑编排（ScoreExchangeManagerImpl）影响**：所有通兑入口（同步/异步/兑鸥 HTTP 网关），含扣加顺序、回滚、状态机、本地流水。

## 历史坑与已排除方案

- [待沉淀]
