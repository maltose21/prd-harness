# 京豆jobs域术语表

> 基于 newsoa.jpos / points-expire / jbeanAccount / jpos.work / jingbean-data-work / jingbean.dataBack.worker 六个应用的代码分析提取，收录本域（定时任务 / 异步批处理）的**代码级黑话**（硬编码常量、枚举值、开关名、缓存 key 前缀、分库标识），供 PRD 内部验证与消歧使用。
> 本表只记本域 worker/批处理特有的编码术语；京豆通用术语（京豆/营销豆/普通豆/回滚/逆向退豆/SN 等）见 `domains/finance/knowledge/glossary.md`，豆种双体系差异见 `bean-types.md`，不在此重复。
> **每条均回源码核实**，含拼写错误的常量按代码原样保留（这正是黑话表的价值），不做“纠正”。

| 业务术语（含代码字段名） | 业务定义 | 易混淆点 / 来源 |
|----------|---------|----------|
| 风控用户线 totalScore < 201 | 京享值（用户积分等级分 totalScore）小于 201 分即判为风控用户，不发放任何会员权益。≥201 才继续走 4 级会员权益匹配（UserScoreLevelEnum） | totalScore 是京享值不是京豆余额；201 是硬编码阈值 [代码验证 newsoa.jpos JpeasTaskServiceBase.isMatchUserLevels] |
| 自营判定 productId < 1000000000 | 商品 productId 小于 10 亿判为自营（isSelfProduct），否则为 POP（isPopProduct = 取反）。评价/晒单发豆时按此过滤自营/POP 类型 | 阈值是硬编码 10 亿，不是查商品中心；另有 OaActivityEntity 用字段“0 自营 / 1 POP”表达同概念，二者不同实现 [代码验证 newsoa.jpos JpeasTaskServiceBase.isSelfProduct] |
| COMMENT_JPEAS_BASE = 20 | 评价/晒单任务发豆的**倍数基数**：实际发豆数 = 规则配置的 issueQuantity × 20 | 是发放倍数不是固定发放量；jifen-soa 有同名同值常量（同源代码） [代码验证 newsoa.jpos JpeasCommentTaskServiceImpl:23] |
| targetType（枚举 TargetType） | 定向活动的动作类型：0 = 投放/发放（AWARD），1 = 扣除（DEDUCT） | 代码注释“1 为扣除 0 为发放”；勿与 EAccountSource 台账来源混淆 [代码验证 newsoa.jpos TargetType 枚举 + JpeasAccountTaskServiceBase:147] |
| EAccountSource（台账来源枚举） | 标识台账明细来自哪种操作：0 接口发放 / 1 接口扣除 / 2 接口强制扣除 / 3 接口回滚 / 4 积分兑换 / 5 任务订单 / 6 任务评价晒单 / 7 任务退货 / 8 任务定向 | 是“台账来源分类”不是豆种；jifen-soa 有同名枚举 [代码验证 newsoa.jpos EAccountSource 枚举] |
| 三库标识 TRANSACTION_TYPE=2 / BACK_TRANSACTION_TYPE=1 / BACK_SPRCIAL_TRANSACTION_TYPE=3 | 过期 FIFO 聚合时遍历的三个流水库：2 = 当前在线库、1 = 历史归档库、3 = 特殊归档库。算应过期普通豆要三库都查全 | 常量 BACK_SPRCIAL 是源码里的拼写错误（应为 SPECIAL），按原样保留；值 2 才是“当前”而非最大值语义 [代码验证 points-expire JingBeanExpireBeansCalcServiceImpl:48/52/56] |
| yearOffset（0 / -1 / -2） | 过期计算的年份偏移：0 = 过期当年普通豆（次年 1-1 起算），-1 = 过期去年普通豆，-2 = 过期前年普通豆。不同站点/积分类型偏移不同（如伊藤积分 -2、青绿/碳/7鲜 -1） | 是“往前推几年过期”不是有效期年数；配在 PointsTypeEnums 每个枚举项里 [代码验证 points-expire PointsTypeEnums + UserYearBalanceBeansCalcTaskServiceImpl:153 注释] |
| compareType（1 / 2 / 3，默认 3） | 过期京豆数 mysql 与 hbase 双维校验口径：1 = 只以 mysql 计算为准，2 = 只以 hbase 计算为准，3 = 两者相等才为准（默认 3） | 默认值 3（双维相等）是最严口径；1/2 是降级信任单边 [代码验证 jbeanAccount ExpireJpeasStep4Action:72/81] |
| regType = 130（总代用户） | 用户注册类型 regType==130 表示总代用户，过期批处理直接排除（checkGeneralAgent 返回 true 跳过；jbeanAccount 侧置 type=11 并 return） | 效果是“总代豆不参与年度过期扣除”，靠调用方排除实现，非余额侧标记 [代码验证 points-expire UserYearStatisticsCalcHandler:397 + jbeanAccount ExpireJpeasAction:249] |
| poolManage（豆池扣减开关，=1 才扣） | 活动豆池是否参与预算扣减的配置：poolManage==1 才执行豆池余额扣减，其余值一律不扣减并返回成功。取值先读缓存后回源 DB | 不等于 1 时是“静默不扣、返回成功”，容易误判为扣减成功 [代码验证 jpos.work BusinessAccountsServiceImpl.subtractBusinessAmount] |
| forceBalance（=1，比对筛选标志） | 豆池账户是否纳入“余额-缓存比对修复”的筛选标志：比对查询条件为 PoolManage=1 AND forceBalance=1 | 是“参与余额比对/修复”的筛选位，不是扣减开关（扣减看 poolManage）[代码验证 jpos.work BusinessAccountsMapper.xml queryCompareBusinessAccount:48] |
| POOL_BALANCE_NEVIGATE_PREFIX（负豆池标记 key） | 标记豆池余额为负的缓存 key 前缀（POOL_BALANCE_NEVIGATE_PREFIX_ + businessId），豆池比对时用于标识/告警负余额 | 常量名 NEVIGATE 是源码拼写错误（应为 NEGATIVE），按原样保留 [代码验证 jpos.work Constants:136 + PoolCompareListener:86] |
| activity_type（1 有 7 天宽限 / 2 无宽限） | 活动到期自动停止的宽限规则：activity_type=1 时到期后再 +7 天（DATE_ADD end_date INTERVAL 7 DAY）才判过期停止；activity_type=2 时到 end_date 立即停 | 决定“过 end_date 后还能不能继续发”；查过期活动 SQL selectExpireActivity 里生效 [代码验证 jpos.work ActivityMapper.xml:508-509] |
| 523321（硬编码排除活动 id） | 过期/临期活动扫描 SQL 里被硬编码写死排除的活动 id（… and id != 523321），恒不纳入到期治理 | 魔法数字，散落在 jpos.work / newadmin.jpos / jifen-soa 多处 SQL；改动需同步多仓 [代码验证 jpos.work ActivityMapper.xml:744] |
| contrastDeductSwitch（DUCC，默认 0 关） | 扣豆前统计比对开关：开启后扣真实豆前先做 mysql/hbase 统计比对 | 与 compareType 配合；0 关 1 开 [代码验证 points-expire DuccConfig:25] |
| realDeductSwitch / isRealDeduct（DUCC，默认 0 关） | 真实扣豆总开关：关闭时只计算不真正调台账扣豆（演练/影子模式），开启才真实扣减 | isRealDeduct() 是它的判定 getter；上线过期扣豆前的安全阀 [代码验证 points-expire DuccConfig:49/165] |
| marketingExpiresSwitch（DUCC，默认 1 开） | 查询营销豆过期开关（默认开启） | 默认值是 1（开），与多数开关默认关不同 [代码验证 points-expire DuccConfig:43] |
| reSetExpireBalanceByNormalExpendSwitch（DUCC，默认 false） | 是否按“过期前的普通豆支出”重算并重置应过期数量的开关 | 影响过期数最终口径；默认关 [代码验证 points-expire DuccConfig:115] |
| imitatePushSwitch（DUCC，默认 false） | 模拟推送开关：开启时过期提醒只走模拟不真实触达用户 | 触达演练用；勿与真实推送阈值 appPushThreshold 混淆 [代码验证 points-expire DuccConfig:109] |
| expireIsStop（配置，默认 false） | 过期任务的总停止开关（布尔），控制过期链路是否停跑 | 配在 newsoa.jpos XmlConfig，非 points-expire 的 DUCC [代码验证 newsoa.jpos XmlConfig:110] |
| Jimdb key 前缀族（lyb_ / user_year_balance_ / expire_notice_app_days_ / expire_notice_sms_days_） | 过期计算与提醒的缓存 key 前缀：lyb_{year}_{pin}=年底余额中间值；user_year_balance_{year}_{site}_{tenantId}_{pointsType}_{pin}=用户年底余额信息（有效期 20 天）；expire_notice_app_days_ / expire_notice_sms_days_ =过期提醒 App/短信去重 key（7 天内发一次） | 种子里的“expire_t / year_”未在代码中作为独立 key 前缀出现；实际前缀以本列为准（另有 taskId 用 "year_expire_push"）[代码验证 points-expire RedisPrefixEnums + JingBeanExpireBeansCalcServiceImpl:104] |
| hisdb1~12 / hisjingbean001~012（历史归档 12 分库） | 明细归档迁移的 12 个历史归档分库：数据源 bean 名 hisjingbean001…012，逻辑库 key hisdb1…12 一一映射 | 与在线 24 分库区分；归档 worker 专用 [代码验证 jingbean.dataBack.worker spring-worker-back-datasource-dbcp.xml] |
| appId = jingbeanDataMigrationWorker | 明细归档迁移 worker 的应用标识（appId/applicationId 同值），本地备份路径也用它 | 是归档 worker 的固定 appId，非京豆业务应用名 [代码验证 jingbean.dataBack.worker spring-cw-worker.xml:11] |
| filter.incomeExpendMq.switch（大小写不一致坑） | 收支流水 MQ 过滤开关（默认 false）；同一 DuccConfig 里配套的日期范围 key 却是 filter.**I**ncomeExpendMq.dateRange，首字母大小写不一致 | 两个 DUCC key 大小写不统一（switch 用小写 i、dateRange 用大写 I），配置时极易配错导致过滤不生效 [代码验证 jingbean-data-work DuccConfig:16/23] |
| handlerMessage.type（1 主站京豆 / 2 商业化含宠粉币） | 收支统计消息处理类型（incomeExpend.handlerMessage.type）：1 = 主站京豆（处理 topic JingbeanSysmess），2 = 商业化积分（B 商城与宠粉币数据台账库，处理交易流水 binlake） | 种子“宠粉币=type 2”不够准：type=2 是“B 商城 + 宠粉币”商业化双库，不止宠粉币 [代码验证 jingbean-data-work IncomeExpendHandlerMessageTypeEn] |
| 幂等码 0000 成功 / 0004 重复 | 调京豆台账接口的统一返回码：0000 = 请求成功，0004 = 重复操作/重复交易（幂等命中）。批处理据此判定“已处理过、可安全跳过” | 0004 是“重复”不是失败，需按成功语义放过；多仓多枚举共用此码（JingBeanResultCode / MarketingBeansResultEn 等）[代码验证 points-expire/jbeanAccount/jingbean-data-work 各 ResultCode 枚举] |
| PointsTypeEnums（站点-租户-积分类型路由枚举） | 过期计算的分库分表与年份偏移路由表：每项含 site（如 301 京东主站 / 305 7鲜 / 325 京喜 / 339 兑鸥·天地汇）、tenantId、pointsType、yearOffset、dbNumber、tableNumber、是否历史备份等 | 是“站点+租户+积分类型”三元组的路由配置，过期批处理按此定位遍历哪些库表 [代码验证 points-expire PointsTypeEnums] |

<!-- 新增术语追加在表格末尾 -->
