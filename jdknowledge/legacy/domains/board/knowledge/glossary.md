# 京豆board域术语表

> 基于 jpos-board（看板后端）/ jpos-board-frontend（看板前端）代码分析提取，收录本域代码级黑话（下划线哨兵、Redis key 族、阶梯列名、拼错标识符等），供 PRD 内部验证与消歧使用。
> 本表只解释「代码里长什么样、含义是什么」，不作 PRD 正文输出；看板是京豆数据的只读展示/统计层，不持有京豆 SoT。

| 业务术语（含代码字段名） | 业务定义 | 易混淆点/来源 |
|--------------------------|---------|---------------|
| statType 下划线哨兵 | 统计维度的字符串模板，用 `_` 分隔各维度、缺省维度留空占位。**下划线个数不是随意的，是"载重魔法值"**：不同报表用不同纯下划线串当哨兵去查库里预聚合的汇总行 | 同一字段 statType 在不同报表语义完全不同，靠下划线个数区分 [代码验证 ParamUtil.java / JingBeanBusinessServiceImpl.java] |
| `"____"`（4下划线，年度汇总哨兵） | 年度京豆汇总。定时任务 `YearDataServiceImpl.calculate()` 用 statType=`____` 查当年 SUM，结果缓存到 Redis `sum_bean_year` | 4 个下划线；对应"当年京豆数据"看板 [代码验证 YearDataServiceImpl.java:34] |
| `"______"`（6下划线，TOP 全量总和哨兵） | 求 TOP 榜单的全量总和。`querySumTop()` 取 TOP N 后，用 statType=`______` 查库里的全量 SUM，减去 TOP 各项得到"其他"合计行 | 6 个下划线；专用于算 TOP 榜的"其他"兜底 [代码验证 JingBeanBusinessServiceImpl.java:484] |
| `"_____"`（5下划线，活动近7天哨兵） | 活动收支近 7 天统计。`ActivityIncomeExpendStatController.query7Days()` 用 statType=`_____` 查活动收支占比 | 5 个下划线；注意代码里注释掉的旧值是 `"___"`（3下划线），现用 5 [代码验证 ActivityIncomeExpendStatController.java:72] |
| `"___"`（3下划线，用户活跃/持有近7天哨兵） | 用户活跃阶梯占比、用户持有阶梯占比的近 7 天查询哨兵。`UserActiveRatioController` / `UserHoldRatioController` 的 query7Days 与 queryByPage 都用 `___` | 3 个下划线；同时被"用户活跃"和"用户持有"两个报表复用 [代码验证 UserActiveRatioController.java:53,69 / UserHoldRatioController.java:53,69] |
| `"_"`（1下划线，用户维度占位哨兵） | 用户领豆花豆统计的单维度占位。`UserIncomeExpenditureStatController.query7Days()` 用 statType=`_`；`buildUserStatType()` 拼 `plusLevel_scoreLevel`，两者都空时退化为 `_` | 1 个下划线；用户维 statType = plusLevel + "_" + scoreLevel [代码验证 UserIncomeExpenditureStatController.java:64 / ParamUtil.buildUserStatType] |
| REAL_EXPEND_SUM / REAL_INCOME_SUM / REAL_EXPEND_UV / REAL_INCOME_UV（Redis key 族） | 实时京豆数据缓存 key，模板 `REAL_XXX_%s_%s`。**双占位符：第一个=日期，第二个=erp（活动申请人）**；erp 为空串时表示"全部维度"，非空时表示"活动申请人维度"。EXPEND=支出/发豆，INCOME=收入/花豆，SUM=金额累计，UV=去重人数 | 双占位是"日期_erp"不是"日期_pin"；实时数据只缓存 3 天（REAL_TIME_DATA_CACHE_DAYS=3） [代码验证 RealTimeDataServiceImpl.java:23-27] |
| LOCK_MQ_FINANCE_DETAIL（Redis 锁 key） | 消费财务京豆流水 MQ 时的幂等锁，模板 `LOCK_MQ_FINANCE_DETAIL_%s`，占位符为 transactionCode（交易码）。setNX 抢锁成功才处理，锁 10 分钟过期 | 用于 MQ 消息去重防重复累加，锁维度是交易码 [代码验证 RealTimeDataServiceImpl.java:29,45] |
| activity_monitor_result（Redis key） | 活动监控结果缓存 key，常量 `ACTIVITY_MONITOR_RESULT = "activity_monitor_result"`，存首页活动监控看板的统计结果 | 与同类 `ACTIVITY_STATISTICS_NUM_`（有效活动数量前缀）区分 [代码验证 ActivityServiceImpl.java:76] |
| sum_bean_year（Redis key） | 当年京豆汇总数据缓存 key，常量 `SUM_BEAN_YEAR_KEY = "sum_bean_year"`，存 `____` 哨兵查出的年度 SUM JSON | 与 statType `____` 哨兵配对使用 [代码验证 YearDataServiceImpl.java:26,39] |
| isStatus1 / isStatus2 / isStatus3（活动预警三标志位） | BoardActivity 上的三个活动预警标志位，命中置 1：**isStatus1=不活跃、isStatus2=临近阈值、isStatus3=临近过期**。来源是 ActivityStatusDayStat.status（1=不活跃/2=临近阀值/3=临近过期）映射而来 | **不是"用户活跃三态"**，是"活动"的三种预警状态；三个是并列独立布尔位，可同时为 1 [代码验证 ActivityServiceImpl.java:426-455 / BoardActivity.java:41-45] |
| plusType（会员类型，字符串枚举） | 用户持豆明细里的 PLUS 会员类型：**"100"=PLUS会员(正式)、"200"=PLUS会员(试用)、"300"=非PLUS用户**，其它值展示 `--` | 与 EPlusLevel 枚举同义（PLUS=100/TRIAL=200/OTHER=300）；注意值是字符串不是数字 [代码验证 UserBeansDetailServiceImpl.java:62-69 / EPlusLevel.java] |
| amountRange（高持豆金额区间，单字段4档） | 用户持豆大于 1 万的金额区间**单选字段**（不是 4 个字段），前端 4 个档位：**1=10001-99999、2=100000-499999、3=500000-999999、4=1000000以上** | 是一个 String 字段取值 1~4，不是 amountRange1/2/3/4 四个字段；对应表 `user_beans_detail_greater_than_10000` [代码验证 CommonQuery.java:114 / userBeansDetail.html:56-62] |
| userType（用户类型，字符串枚举） | 用户持豆明细里的用户类型：**"1"=非企业用户，其它值=企业用户** | 只有二值判断（=="1" 与 else），没有更细分档 [代码验证 UserBeansDetailServiceImpl.java:72-75] |
| scoreLevel（京享值级别，6档） | 京享值价值分层 statType 维度，**6 档**：0=无京享值用户、1=200及以下(企业/风险用户)、2=201-4999(低价值)、3=5000-9999(一般价值)、4=10000-19999(优质)、5=20000以上(高价值) | 6 档是 0~5；用户维 statType 里排在 plusLevel 之后 [代码验证 CommonQuery.java:100-109] |
| @DataSourceRouter("jpos")（数据源路由注解） | 方法级注解，切到名为 `jpos` 的数据源（=京豆运营平台数据库 jposDataSource）执行查询；不加注解或 `@DataSourceRouter` 无值时走 `default`（看板自库）。看板对运营平台库是跨库查询 | value 缺省为 "default"；routingDataSource 里 default→本库、jpos→京豆运营平台库 [代码验证 DataSourceRouter.java / spring-database.xml:30-34,74-80] |
| ratio_num_1~15（用户持有/活跃阶梯列族） | 用户持有占比 / 活跃占比的阶梯分档数值列，`ratio_num_N`。**新版持有报表白名单到 15（ratio_num_1~15），旧版到 12**；活跃报表用 ratio_num_1~5（高/中/低活跃/沉默/过期） | 列名直接进 SORT_FIELDS 排序白名单，加列必须同步改白名单否则排序报错 [代码验证 UserHoldRatioNewController.java:44-46 / UserActiveRatioController.java] |
| income_num_1~8 / consume_num_1~9（用户领豆/花豆阶梯列族） | 用户领豆花豆统计的阶梯分档列：领豆 income_num_1~8、花豆 consume_num_1~9，都在 UserIncomeExpenditureStat 报表 | 两族在同一个 SORT_FIELDS 白名单里；income=领豆、consume=花豆 [代码验证 UserIncomeExpenditureStatController.java:41-43] |
| expend_ratio_num_1~8 / income_ratio_num_1~5（活动收支占比阶梯列族） | 活动收支占比报表的阶梯分档列：回收(支出)占比 expend_ratio_num_1~8、发放(收入)占比 income_ratio_num_1~5 | 属活动收支报表（ActivityIncomeExpendStat），与用户维的 ratio_num 不同族 [代码验证 ActivityIncomeExpendStatController.java:44-46] |
| topOrder / order（TOP 榜排序枚举，4值白名单） | 事业部/品类 TOP 榜的排序字段，`checkSumOrder` 强校验只允许 4 值：**expend_sum(发豆量)、income_sum(花豆量)、expend_uv(领豆UV)、income_uv(花豆UV)**，其它值抛"不支持排序类型" | 硬白名单，非这 4 值直接报错；topType 则是 TOP 维度（品类/事业部），别混 [代码验证 JingBeanBusinessServiceImpl.java:697-701] |
| momnitor（monitor 拼错，前端 DOM id 前缀） | 首页活动监控看板的 DOM id 前缀，正确拼写应为 monitor。`momnitor_1~8` 对应活动状态 8 项（使用中/按订单/按接口/按直发/审核中/审核通过/审核驳回/临近到期），class 也拼成 `activity-momnitor` | **拼写错误但已成事实契约**，前后端约定 id 都用错拼；改正会断链 [代码验证 jpos-board-frontend index.html:241-288 / index.js:540-548] |
| freese（freeSelect 变量名拼错） | 前端多个筛选页的下拉选择器实例变量名，正确应为 freeSel/freeSelect 缩写。`var freese = new freeSelect(...)`，用于 PLUS会员/活动状态等条件下拉 | **拼写错误但全站统一沿用**，多页面 table.js 里 `if(name=="plusLevel" && freese)` 都依赖此拼写 [代码验证 jpos-board-frontend userIncomeExpend.html:208 等多处 / table.js:193] |

<!-- 新增术语追加在表格末尾 -->
