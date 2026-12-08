# jd-sep 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：16-jd_sep.md §4/§6/§9 风险与边界段 + jd-sep 源码确认。
> 本应用是京豆消费方，风险聚焦"调京豆时的边界/坑/口径不确定项"。

## 消费方调用风险（来自业务规则与代码事实）

- **回滚两步法的隐式依赖**：回滚前必须先用兑换单 uuid 再扣一次以确认幂等态，再用新 uuid 回滚（sn 仍=兑换单 uuid）。若上游误改 uuid 复用规则（OptSameUuid），可能导致台账错配或重复回滚。[BR-SEP-003/017]
- **回滚专用二级业务编号必须配齐**：回滚走 rollBackSecondBusinessId 与正向台账区分；DUCC 多租户配置若漏配该字段，回滚台账会与正向混淆。[BR-SEP-004；JingBeanProperties.java:95-97]
- **京豆场景白名单拒绝静默返空**：京豆渠道仅允许 默认/积分兑换/运营手动发放/运营手动扣减 四种场景，其余场景查询返 0、操作返空（非抛错）。调用方若用非白名单场景调京豆，会得到"成功但无效果"的静默结果。[BR-SEP-010；JingDouSupplier.java:40-45,109-111]
- **多租户匹配不到直接抛错**：DUCC 京豆租户配置按 businessGroup 匹配，匹配不到直接抛 RuntimeException（"buildRequest info is null!"）。新业务组接入未配置豆池会硬失败。[BR-SEP-007；SevenFreshSupplier.java:185-193]
- **发豆失败被"吞"为任务成功**：发豆接口失败时任务仍标 SUCCESS（不阻塞队列），失败靠落"兑换失败结果"任务异步驱动回滚。监控若只看任务成功率会漏掉发豆失败。[BR-SEP-014；SendJingBeanHandler.java:74-82]
- **京豆商品上架强依赖豆池查询可用**：配置/查询京豆商品时实时调豆池查询，豆池查询失败即抛"无商品"阻断上架。京豆服务侧豆池查询抖动会直接影响 SEP 运营配置。[BR-SEP-025]
- **新旧 Supplier 开关切换风险**：scoreNewSupplier 开关 + 业务组白名单(sep.new.white.bisiGroupList)决定走新/旧适配，新逻辑按 supplier 字段反射取 Bean。开关与白名单不一致可能路由到错误适配层。[BR-SEP-011；SupplierHolder.java:63-64,114]
- **过期日缺省口径**：积分适配层若京豆未返回过期时间，默认到期日取当年最后时刻——这是 SEP 侧的兜底假设，与京豆服务侧真实过期口径可能不一致。[BR-SEP-023；ScoreAdapterNewSupplier.java:436-448]

## 跨域口径不确定项（需与京豆域交叉校验）

- **退豆有效期类型未在本仓坐实**：积分回滚有效期类型枚举（统一有效期=1/原有效期=2）已定义，但在京豆退豆链路的精确落点未在 SEP 仓完全坐实。京豆退豆"按原有效期 vs 重算"的真相在京豆域（marketingbeans reverse-semantics：主路径继承原有效期、降级 180 天）。**不在 sep 域单方面定论**。[BR-SEP-021；ScoreRollbackTypeEnum.java:11-14；交叉校验 → domains/finance reverse-semantics]
- **京豆余额/过期分桶算法不在本仓**：SEP 仅为消费方，无法确认豆的过期分桶算法、营销豆vs普通豆记账口径。涉及这些维度必须查京豆域（jifen-soa/marketingbeans/JPOS）。[16-jd_sep.md §9/§10]
- **权限位/风控级别运行期取值依赖部署**：豆池配置含权限位/风控级别/单笔发放阈值/营销豆标识，属性定义清晰但运行期实际取值依赖 DUCC 部署配置，静态代码层不可证伪。[BR-SEP-028]

## 三个豆池物理隔离（运维边界）

京豆接入有三个物理隔离豆池别名：xstore-history-data(七鲜历史)、points-qinglv-lf(青绿)、ztcs(积分换豆发放/豆池查询)。跨豆池误用别名会导致操作落到错误豆池。[bean 定义 spring-config-jsf-consumer.xml:173-186（web-soa）；别名取值 application.properties——web-man:53/88/187/188]

## 历史坑与已排除方案

- [待PM补充]

## 待沉淀

- 历史线上事故/复盘、京豆服务侧接口变更对 SEP 的影响、各业务线豆池配置踩坑记录 —— [待沉淀]
