# admin.shoppingbeans.jd.local common-risks

> 从源码注释、异常分支、任务/监听命名和关键方法职责中提取的易错点。

## 易错点

- `RefundGreenTaskWorkServiceImpl.saveAcfOrderAccount4PlusScore`：退款逆向必须同步台账，否则返豆与财务不一致。
- `ShoppingBeansRpcServiceImpl.validateQueryOrderSendBeansList`：订单发豆列表查询有参数校验，批量查询需控制入参。
- `OrderGreenCalcTaskServiceImpl.calcPointsQianHuoChuShanScore`：不同业务线计算不同，不能把 Plus 规则套到黔货出山。

## PRD 检查建议

- 涉及写操作时补齐幂等、失败重试、对账和可追溯字段。
- 涉及异步任务或 MQ 时，不承诺同步完成，需写清处理中、失败和补偿路径。
- 涉及跨仓调用方向时，按 capabilities.md 继续查下游系统事实。

## [TRD-批次2-购物返豆]

- 多倍返资料存在多份上线/配置/依赖文档，旧版上线方案已标弃用；同一规则应以配置文件、商家后台接口、PLUS多倍返需求设计和Q4提前关闭说明中的最新口径为准。（来源:TRD-2025-Q2-16-多倍返上线+TRD-2025-Q4-多倍返提前关闭,业务描述未代码确认）
- 多倍返预返与实返口径不同：预返按当前时间找有效活动，实返需要按下单时间计算；若只按活动当前状态判断，提前关闭活动可能误影响已下单订单。（来源:TRD-2025-Q2-16-多倍返配置文件+TRD-2025-Q4-多倍返提前关闭,代码已验证RebatePredictPointsHandler.calcPoints）
- 多倍返缓存、本地缓存、binlake同步和审批回调MQ共同影响活动生效，任何一个环节延迟都可能导致商详/购物车预返和实返命中不一致。（来源:TRD-2025-Q2-16-多倍返配置文件,代码已验证RebateActivityRefreshCacheWorkServiceImpl/RebateActivityCacheHelper）
- 施坦威不计费配置必须区分门店ID和天选订单 `orderType_sendPay` 组合；配置缺漏会导致正向或逆向计费口径不一致。（来源:TRD-2025-Q2-10-施坦威计费最终版,代码已验证BillingServiceImpl.billing）
- 超过13个月退款业务存在用户侧追回与商家侧退豆费口径不一致风险；当前TRD给出的“尝试追回”方案需要历史库/实时库分支开关，未命中代码锚点的追回规则未写入业务规则正文。（来源:TRD-2025-Q1-14-超13月退款,业务描述未代码确认）
- 手动领豆后退款存在竞态：退款查询时未返豆不扣豆，但稍后用户领取成功会产生发放流水，逆向任务需再次查流水并补插扣回任务。（来源:TRD-2025-Q2-33-手动领豆退款漏洞,代码已验证RefundAccountTaskWorkServiceImpl）
- PIN待领取豆总数和订单批量查询均是展示类接口，必须保留降级、入参校验和并发控制，不能把展示实时性承诺为账务强一致。（来源:TRD-2025-Q2-23-PIN待领取豆+TRD-2025-Q2-30-批量订单查京豆,代码已验证ManualCollectServiceImpl.getManualCollectNumber/ShoppingBeansRpcServiceImpl.queryOrderSendBeansList）
- 七鲜/买菜指定豆池发豆会引入豆池参数不稳定风险，需要强化发豆监控和异常记录；该TRD未给出当前代码锚点，写PRD时不得补编类名。（来源:TRD-2025-Q1-13-七鲜购物送豆下沉,业务描述未代码确认）
- 青绿美妆无礼盒返分涉及子单维度、memo、ACF类型和退款扣分回溯；若退款只按订单维度扣分，可能误扣非美妆或非无礼盒发放。（来源:TRD-2025-Q3-13-青绿返分设计,代码已验证RefundGreenTaskWorkServiceImpl.performTask/OrderGreenJpeasTaskWorkServiceImpl.greenAwardJpeas）
- 青绿HBase迁移采用双写、读新无数据读老和开关切换；切换期如果关闭老写或老读过早，会造成历史台账无法查询。（来源:TRD-2025-Q4-青绿HBase迁移,代码已验证HbaseWorkService）
- 购物不返豆原因记录表和消息防重表清理只应删除保留期外历史数据；删除条件缺少表序、结束ID、原因编号或时间边界时会产生不可逆审计风险。（来源:TRD-2025-Q4-购物不返豆原因记录表系分,代码已验证CalcFilterReasonLogCleanupJob/DuccWorkerConfig）
- 购物返利worker积压SQL治理明确规避跨分片子查询；若新扫描SQL继续跨分片取maxId，会重复触发线上积压和慢SQL风险。（来源:TRD-2026-H2-13-购物返利worker积压系分）
- DongSchedule接入同时包含关闭冗余积压扫描任务；只新增任务不下线旧任务会重复扫描同一类待处理数据。（来源:TRD-2026-H2-13-购物返利worker积压上线,业务描述未代码确认）
- 商品号段解耦TRD要求购物车预返接口接收商品标且“不兜底查”；若上游未透传 `flbusimodel`，本应用不应自行按旧号段补猜自营/POP。（来源:TRD-2026-H2-9-购物车预返豆批量查询接口）
- `2026-H1/32_评价退货扣豆重复需求` 抓取正文实际是卡中台 `MyVirtualCardService` 长接口文档，未发现购物返豆/扣豆业务正文；本批未将其写入系统事实。（来源:TRD-2026-H1-32-评价退货扣豆重复上线方案,过期/错页未写入）
- `2025-Q2/12_订单完成push增加京豆数量__概要设计` 抓取正文实际为卡中台订单推卡PRD，不属于购物返豆；本批仅保留同需求下《返豆规则》页中的sendpay规则线索。（来源:TRD-2025-Q2-12-订单完成push概要设计,错页未写入）

## [TRD-批次6-admin.shoppingbeans.jd.local]

- TRD-2026-H1-4蓝胖子下线清单显示购物返利work已是DongBoot但仍处于待测试，基础镜像为`java-dongboot-centos7-dongjdk8:v4`且部署耗时较长；购物返豆治理需求需单独验收worker部署和回滚窗口(来源:TRD-2026-H1-4-蓝胖子下线清单)。
- TRD-2026-H1-4蓝胖子下线还涉及商业化豆池报警、积分冻结worker/soa等应用待CR或待确认下线；购物返豆侧不能替其他域承诺下线完成，只能记录自身worker状态(来源:TRD-2026-H1-4-蓝胖子下线清单)。
- TRD-2025-Q1-21带量压测文档提到影子Jimdb、豆池缓存和用户缓存；购物返豆若复用相同缓存治理策略，需确认缓存key隔离后再压测，不能默认沿用营销豆台账配置(来源:TRD-2025-Q1-21-带量压测对外服务台账,业务描述未代码确认)。
