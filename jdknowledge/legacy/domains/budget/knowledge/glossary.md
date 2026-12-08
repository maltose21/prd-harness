# 京豆budget域术语表

> 基于 jingbean_erp（京豆预算管控/京豆池 ERP）代码分析提取，收录本域代码级黑话（豆池建/改字段、报警开关、过期设置、授权开关等），供 PRD 内部验证与消歧使用。
> 技术字段名/枚举值仅供内部验证，不出现在 PRD 正文（遵循核心原则"全文业务语言"）。

| 业务术语（含代码字段名） | 业务定义 | 易混淆点/来源 |
|----------|---------|----------|
| 京豆池 / 活动（BusinessAccounts 表，businessId） | 京豆发放的预算管理单元。一个"活动"对应一个"京豆池"，同一个 `businessId` 既是活动 ID 也是豆池 ID；发放从对应豆池扣减额度 | 代码里"活动"和"豆池"是同一实体（DAO 注释"根据活动ID查询京豆池"）。区别于 finance 域 JfPool 概念 [代码验证 BusinessAccount.xml] |
| 悲观用户余额开关（pessimisticUserBalance） | 挂在"调用方-活动授权关系"（CallerBusiness）上的整型开关字段。**创建授权（createCallerBusiness）时强制非空校验**，为空直接拒绝并返回 "pessimisticUserBalance param is null" | 强校验非空这一点已坐实（JingbeanServiceImpl:549）；但"悲观"具体触发什么运行时行为（是否对用户余额加悲观校验/锁）在 erp 代码内无注释、无实现分支，**语义[待确认]**，可能在下游消费方（jifen-soa）生效 [代码验证 CallerBusinessInfo.java:26 + JingbeanServiceImpl:549] |
| 关联普通豆池id（relationBeanPoolId / relation_bean_pool_id） | 营销豆池上挂的"关联普通豆池"ID（Long）。用于把营销豆池关联到一个普通豆池，是跨豆种（营销豆↔普通豆）的关联字段 | 代码注释明确"关联普通豆池id"；与 `isMarketing`（是否营销豆池）配套出现——只有营销豆池才需要挂普通豆池。改池接口（modifyBusiness）写入 [代码验证 BusinessAccount.java:82 + ModifyBusinessAccountsReq.java:54] |
| 启用池状态（poolManage / PoolManage） | 字符串开关。`poolManage=1` 表示"对池子进行扣减操作"，否则不扣减。**建池（createActivity）时必填**，为空拒绝并返回 "poolManage param is null"（日志称"启用池状态 为空"） | 与 forceBalance 是一对池子扣减控制字段：poolManage 控制"扣不扣"，forceBalance 控制"能否扣成负"。必填已坐实 [代码验证 ModifyBusinessAccountsReq.java:31 + JingbeanServiceImpl:171] |
| 强制余额（forceBalance，改池 VO 拼作 forceBlanace） | 整型开关。`forceBalance=1` 表示"池子扣减不能为负"，否则池子余额可被扣为负数 | **字段名在不同 VO 拼写不一致**：建池 `CreateActivityReqVo.forceBalance` 正确，改池 `ModifyBusinessAccountsReq` 误拼为 `forceBlanace`（getForceBlanace）。DB 列名 `forceBalance`（驼峰非下划线）。语义与 poolManage 配对 [代码验证 ModifyBusinessAccountsReq.java:33] |
| 报警状态（alarmStatus / AlarmStatus） | 豆池报警状态，Short。`0`=可报警（未报警，建池时初始化为 0）；`1`=已报警。报警 worker 只捞 `AlarmStatus=0` 的池子，报警后置 `AlarmStatus=1` | 与 alarmType（报警渠道）、beanAlarm（报警总开关）三者区分。0/1 语义已坐实 [代码验证 BusinessAccount.xml:190/194] |
| 报警类型/渠道（alarmType / AlarmType） | 报警发送渠道，Short。`1`=邮件报警（发 alarmEmail）；`2`=短信报警（发 alarmPhone）；`3`=全报警（邮件+短信都发） | 1/2/3 三值语义已坐实于报警 worker 分支 [代码验证 BusinessAccountAlarmServiceImpl.java:32-37] |
| 报警总开关（beanAlarm / BeanAlarm） | 京豆余额报警的总开关，Integer。`BeanAlarm=1` 时该池才进入报警扫描（worker 查询条件 `BeanAlarm=1 and AlarmStatus=0 and AlarmType is not null` 且余额低于报警阈值） | 与 businessAlarm（另一报警字段）区分；与 alarmStatus（是否已报过）、alarmType（走哪个渠道）区分。开=1 已坐实 [代码验证 BusinessAccount.xml:190] |
| 自定义过期设置码（expireSettingCode / expire_setting_code，值=1 → USER_REQUEST_EXPIRE_TIME） | 豆池过期时间设置方式，String。值 `"1"` 对应枚举 `ExpireSettingTypeEn.USER_REQUEST_EXPIRE_TIME`，含义"使用入参中的自定义（过期时间）"，即过期时间由发放入参指定 | 建池/改池写入。与 expireUnit（过期单位）、expireRule（cron 表达式）配合定义豆池过期规则。枚举值"1"及描述已坐实 [代码验证 ExpireSettingTypeEn.java:12 + BusinessAccount.java:107] |
| 是否支持换Pin（reSetPin，PointFlagEnum.RE_SET_PIN，hitValue=1） | 积分类型标签场景之一。标签 Map 里 key=`reSetPin`、命中值=`"1"` 表示"当前积分类型支持换Pin"，空或其他值表示不支持；**初始化后不可修改** | 值是字符串 `"1"` 非整型；判定方法 `PointFlagEnum.isNeedReSetPin(map)`。属于 pointsType（积分类型）的标签体系 [代码验证 PointFlagEnum.java:15/60] |
| 是否营销豆池（isMarketing / is_marketing） | 豆池性质标识，Integer。建池时不传默认 `0`（普通活动/普通豆池）；`1` 表示营销豆池。营销豆池才需配 marketingEffectiveDays 和 relationBeanPoolId | 决定该池发普通豆还是营销豆的产品级开关。默认 0 已坐实（JingbeanServiceImpl:177） [代码验证 BusinessAccount.java:73 + JingbeanServiceImpl:177] |
| 营销豆池有效天数（marketingEffectiveDays / marketing_effective_days） | 营销豆池发放的营销豆有效天数，Integer。建池时不传默认 `0`。营销豆有效期=发放日+此天数 | 仅营销豆池（isMarketing=1）有意义；对应 finance 域"营销豆=发放日+配置天数"的配置来源。默认 0 已坐实 [代码验证 BusinessAccount.java:78 + JingbeanServiceImpl:181] |
| 过期单位（expireUnit / expire_unit） | 豆池拓展过期的时间单位，String。`1`=天、`2`=周、`3`=月、`4`=季度、`5`=年 | 与 expireRule（cron）、expireSettingCode 组成过期规则三件套。取值定义来自字段注释 [代码验证 BusinessAccount.java:92-96] |
| 过期规则表达式（expireRule / expire_rule） | 豆池"拓展过期"的规则 cron 表达式，String | 是 cron 表达式而非天数；与 expireUnit/expireSettingCode 区分 [代码验证 BusinessAccount.java:99-101] |
| 积分类型（pointsType / points_type） | 多积分体系标识，Integer。用于区分不同积分/租户体系；reSetPin 等标签（PointFlagEnum）挂在积分类型上，创建时校验积分类型不可重复 | 与 tenantId（租户）、site（站点）同为多租户维度；不传时按开关取默认值（defaultPointsType）。"积分类型"命名来自代码注释 [代码验证 BeansPoolShare.java:25 + PointInfoServiceImpl.java:39] |

<!-- 新增术语追加在表格末尾 -->
