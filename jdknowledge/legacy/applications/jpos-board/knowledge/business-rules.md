# jpos-board 业务规则（权威正文）

> 本文件为 BR 权威副本（本应用代码真相）。domains/finance 注册表只索引指向此处。
> 来源：仓库逐文件源码核验（~/jd-repos/jpos-board，146 个 Java 文件，6 模块）。BR-BOARD-01~47 全部以源码为准。
> 锚点列改为 ClassName.method（去行号，行号会随代码漂移）；类/方法均经 codegraph/源码确认存在。技术名仅作内部验证，正文为业务语言。
> BR ID 前缀 **BR-BOARD-**（看板域，避开 BR-INC/CSM/BAL/POP/ACT）。本仓为看板后端正主；看板前端仓 jpos-board-frontend 用 BR-BDF-，二者不冲突。

## 实时收发数据（realtime）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BOARD-01 | 实时流水按交易号幂等：每条财务流水以"交易号"为锁键 setNX 加锁、TTL 10 分钟，加锁失败（已处理过）直接跳过不累加，防 JMQ 重投重复计数 | RealTimeDataServiceImpl.receiveFinanceDetail | 高 |
| BR-BOARD-02 | 收支方向判定：amount>0 记"支出/发豆"（取绝对值累加发豆累计），amount≤0 记"收入/回收豆"（原值累加收入累计）。对"全部"与"申请人 ERP"两维分别累加 | RealTimeDataServiceImpl.receiveFinanceDetail | 高 |
| BR-BOARD-03 | 实时累计 Redis 缓存 3 天 TTL，每次 incrBy 后重置过期时间为 3 天 | RealTimeDataServiceImpl.incrByData | 高 |
| BR-BOARD-04 | 实时累计值读取时若为负值取绝对值返回（防御性，保证看板展示非负），无 key 返回 null | RealTimeDataServiceImpl.getIncrByData | 高 |
| BR-BOARD-05 | 按申请人维度累加前先由豆池业务编号反查申请人 ERP；ERP 为空只计"全部"维度，不计申请人维度 | RealTimeDataServiceImpl.receiveFinanceDetail | 高 |
| BR-BOARD-06 | 豆池→申请人 ERP 映射优先查看板活动同步表（统计日期取昨天，命中需恰好 1 条）；查不到再回源运营平台活动表；结果按 bussinessId 缓存 | ActivityServiceImpl.getActivityErpByBussinessId | 高 |
| BR-BOARD-42 | ➕ 实时领豆/花豆 UV 当前无数据：UV 写入（hSet 去重）四处均已注释停用，查询恒读到空 hash 返回 0，看板实时 UV 实际为占位常 0；UV 真值仅在历史明细场景退化为 1（BR-BOARD-43），二者不可混用 | RealTimeDataServiceImpl.receiveFinanceDetail / queryData | 高 |
| BR-BOARD-44 | ➕ 实时看板查询维度：总权限用户 ERP 入参传空（读"全部"维度），非总权限传本人 dataAuth；默认日期取当天，可指定日期 | RealTimeDataController.queryRealTime | 高 |
| BR-BOARD-47 | ➕ 实时数据来源为财务京豆明细 JMQ：监听器逐条取消息文本，空文本跳过，非空反序列化为财务流水对象后交由实时累计处理；单条反序列化异常不在监听内捕获会抛回 JMQ 触发整批重投，重投由交易号幂等锁（BR-BOARD-01）去重，业务累计内部异常则自行吞掉不影响同批其它消息 | FinanceDetailJmqListener.onMessage / handleMessage | 高 |

## 对外报警与查询（alarmAndExternalQuery）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BOARD-07 | 豆池报警日志同 businessId+同日期幂等：新增前先按 businessId+date 翻一页查已有记录，存在则直接返回已有第一条 ID 不重复插入 | JposBoardServiceImpl.addActivityAlarmLog | 高 |
| BR-BOARD-08 | 报警日志入参强校验：activityId/alarmBalance/balance/businessId/canUseDay/date/reason 任一为空返回参数非法码 | JposBoardServiceImpl.addActivityAlarmLog | 高 |
| BR-BOARD-09 | 对外查询每日发豆：beginDate/endDate 须按 yyyy-MM-dd 可解析否则返参数非法；businessId/beginDate/endDate 缺一不可；无数据返回成功+空列表 | JposBoardServiceImpl.queryBoardActivityDayStat | 高 |
| BR-BOARD-45 | ➕ 报警落库与对外查询全程吞异常：发生异常仅记日志并返回未知异常码（落库）/未知异常（查询），不抛给调用方，对外接口对监控方为弱依赖永不拒绝 | JposBoardServiceImpl.addActivityAlarmLog / queryBoardActivityDayStat | 高 |

## 数据权限（dataAuth）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BOARD-10 | 数据权限三级：配置 type=1 返回"all"（总权限）；type=2 取代理目标 ERP；无配置时按 ERP 是否拥有活动判定（统计日期取昨天），有活动返回本人 ERP，否则"noAuth"。结果按 ERP 缓存 | DataAuthServiceImpl.getDataAuth | 高 |
| BR-BOARD-11 | 单 ERP 数据权限配置最多 2 条，保存时已≥2 条抛业务异常；已存在 1 条则更新否则新增；保存即清该 ERP 权限缓存；类型仅 1/2，代理类型须带目标 ERP | DataAuthServiceImpl.save / DataAuthServiceImpl.check | 高 |
| BR-BOARD-12 | 权限放行：管理员后门（DUCC adminErps 白名单）仅放行 DataAuthController/ToolController 两管理页；普通页要求权限非空且非 noAuth；标记"仅总权限"的页面非 all 不可访问 | DataAuthInterceptor.preHandle / DataAuthInterceptor.isOnlyAllController | 高 |
| BR-BOARD-13 | 非总权限用户查活动状态时强制把 erp 设本人、清空一二三四级部门筛选，实现行级隔离（querySum 只清一二级）；statType 为空断言失败 | ActivityStatusController.queryByPage / ActivityStatusController.querySum | 高 |

## 活动状态监控与临期预警（activityMonitor）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BOARD-14 | 活动监控降级：DUCC activityMonitorDegrade=1 直接返回空监控对象，不查库 | ActivityServiceImpl.activityMonitor | 高 |
| BR-BOARD-15 | 监控结果缓存 60 秒：先读固定 key 命中即返回，未命中查库后 setEx 写回 60 秒 | ActivityServiceImpl.activityMonitor | 高 |
| BR-BOARD-16 | 活动类型三分类：1=订单/2=接口/3=定向，分别计生效中活动数；其它值记错误日志 | ActivityServiceImpl.activityMonitor + ActivityTypeEnum | 高 |
| BR-BOARD-17 | 审批状态三分类：0=审批中/1=已审批/-1=驳回分别计数；其它值记错误日志 | ActivityServiceImpl.activityMonitor + ActivityAuditTypeEnum | 高 |
| BR-BOARD-18 | 临期未审批：deadline=当前时间+审批截止天数（DUCC AuditDeadline，默认 3 天），查 deadline 前仍未审批活动并 UMP 报警，无则计 0 | ActivityServiceImpl.activityMonitor + DuccConfig.getAuditDeadline | 高 |
| BR-BOARD-19 | 已到开始未审批：取近 1 个月内创建、已到开始但未审批活动，剔除 DUCC whiteActivityId 白名单（按",id,"匹配），剩余计数+UMP；白名单空则不过滤 | ActivityServiceImpl.activityMonitor + DuccConfig.getWhiteActivityId | 高 |
| BR-BOARD-20 | 活动活跃态三态：1=不活跃/2=临近阀值/3=临近过期，由状态日表回填到活动对象三个标志位（IsStatus1/2/3），生效中仅统计状态=1 进行中 | ActivityServiceImpl.calculateBoardActivity + ActivityStatStatusType | 高 |

## 活动状态聚合计算（activityAggregate）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BOARD-21 | 活动收支聚合 4 窗口：statType 1=昨天/2=近7天/3=近15天/4=近30天，结束日固定为昨天，按豆池业务编号 group 汇总写统计表 | ActivityServiceImpl.calculateBoardActivityStat | 高 |
| BR-BOARD-22 | 聚合前置校验：先按昨天统计活动数 >0 才执行（清旧统计后分页 200 条/页计算），否则记"京豆活动数据未同步"并跳过 | ActivityServiceImpl.calculate | 高 |
| BR-BOARD-23 | 聚合前清理：删除昨天对应旧统计，每批 1000 条循环删至单批不足 1000 为止（方法注释写"3天前"，实际按昨天日期删） | ActivityServiceImpl.clearBoardActivityStat | 高 |

## 用户/活动阶梯与 TOP 排名（ladderAndTopStat）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BOARD-24 | 用户持有量新版 15 档（<0/=0/1-50/…/≥1000000），档界由 SQL 计算、Controller 仅做表头标注与排序白名单 ratio_num_1~15；旧版 6 档（<0/=0/1-1000/1001-3000/3001-10000/万以上）控制器仍挂载在线（/userHoldRatio），未删除，新旧并存 | UserHoldRatioNewController / UserHoldRatioController | 高 |
| BR-BOARD-25 | 用户领豆 8 档（0/1-5/6-20/21-100/101-200/201-500/501-1000/1000+），花豆 9 档（0/1-200/.../2001-3000/3000+）；档界由 SQL，控制器仅排序白名单+表头 | UserIncomeExpenditureStatController | 高 |
| BR-BOARD-26 | 活动发豆 8 档（0/.../1001-5000/5000+），回收豆 5 档（0/1-50000/50001-200000/200001-500000/500000+）；档界由 SQL，控制器仅表头+白名单 | ActivityIncomeExpendStatController | 高 |
| BR-BOARD-27 | 用户活跃 5 档：高/中/低活跃/沉默/过期，各档输出数与占比；新旧两控制器（/userActiveRatio、/userActiveRatioNew）均 5 档同表头 | UserActiveRatioController / UserActiveRatioNewController | 高 |
| BR-BOARD-28 | 高持豆明细金额区间：amountRange 1=10001-99999/2=100000-499999/3=500000-999999/4=≥1000000；查询恒附加 yn=1（有效） | UserBeansDetailServiceImpl.queryByPage | 高 |
| BR-BOARD-29 | 高持豆翻译：会员 100=PLUS正式/200=PLUS试用/300=非PLUS/其它="--"；用户类型 1=非企业/其它=企业 | UserBeansDetailServiceImpl.queryByPage | 高 |
| BR-BOARD-30 | TOP"其他"合并：超 TopN 时取前 N-1，剩余收支/UV 累加为"其他"行。旧法（querySumTop）"其他"=全量总和减前 N-1；新法（querySumTopNew，事业部 TOP5）逐条累加剩余 | JingBeanBusinessServiceImpl.querySumTop / querySumTopNew | 高 |
| BR-BOARD-31 | TOP 排序字段白名单：仅 expend_sum/income_sum/expend_uv/income_uv 否则断言失败；TOP 维度仅业务分类一/二级与部门一/二级 | JingBeanBusinessServiceImpl.checkSumOrder / queryTopTypeValueList | 高 |

## 历史明细取数与过滤（historyDetail）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BOARD-32 | 历史明细取数依赖京豆明细接口，按 PIN 循环分页拉取（页大小 20），返回码非 0000 即终止并记错，满页继续翻页 | JingBeanBusinessServiceImpl.queryAllTransactionDetails | 高 |
| BR-BOARD-33 | 历史明细六维过滤：申请人 ERP、一/二级部门、活动编号、一/二级业务分类逐项匹配，任一不符即过滤；未找到对应活动的流水丢弃记 warn | JingBeanBusinessServiceImpl.isDetailFiltered | 高 |
| BR-BOARD-36 | 明细签名：调明细接口前用 callerId_businessId_pin_key 做 MD5 签名传入；两条取数路径（JingBeanBusiness/UserJingBean）签名规则一致 | JingBeanBusinessServiceImpl.createJPeasDetailRequest | 高 |
| BR-BOARD-43 | UV 口径：历史明细 UV 为退化值——按"日期"聚合后，凡当日发豆/收豆合计>0 即把对应 UV 硬置为 1（与当日流水条数无关），与实时 Redis UV（已停用，恒 0，BR-BOARD-42）口径不同，不可混用；avg 直接取当日合计（因 UV=1 等同 sum/uv），uv_ratio=发豆UV/收豆UV | JingBeanBusinessServiceImpl.statTransactionDetailsByDate | 高 |

## 历史数据清理（dataCleanup）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BOARD-34 | 删数据双开关：DUCC deleteStatData=1 才执行，循环每批删后再查开关，关闭即中断；保留天数/每批/批间隔均 DUCC 可配（默认 365 天/100 条/100 毫秒） | DeleteStatDataServiceImpl.deleteStatData / clearHistoryData | 高 |
| BR-BOARD-35 | 删数据当前仅清报警日志表；三张统计表清理代码均注释停用——其中 v1/旧 stat 注释"系统不再读取"，v3 表注释"目前系统仍在使用"，停用范围超出旧表，存储膨胀风险更大 | DeleteStatDataServiceImpl.deleteStatData | 高 |

## 部门同步（deptSync）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BOARD-37 | 部门同步：先查所有活动申请人 ERP 部门，无数据返回 0 且不清表；有数据则清空用户部门表后全量落地，返回落地条数 | DeptServiceImpl.pushUserDept | 高 |

## 基础设施（infra）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BOARD-38 | 定时任务互斥：任务名生成 enable/lock key；enable=true 才执行，以任务名 setNX 加 10 分钟锁，已被他机持锁则跳过，结束 del 锁，保证集群单实例 | TaskAspect.aroundTask | 高 |
| BR-BOARD-39 | 多数据源路由：带数据源路由注解方法切到运营平台库只读取活动信息，方法结束还原原数据源（默认看板自有库），运营平台库只读不写 | RoutingDataSourceAspect.around | 高 |
| BR-BOARD-40 | 年度汇总覆盖式：当年累计（statType="____"，1月1日~昨天）全量 set 固定 key（无 TTL），查询直接读，空返回空对象 | YearDataServiceImpl.calculate / queryData | 高 |
| BR-BOARD-41 | statType 拼接：用户维度=会员级别_京享值（缺位补空段）；活动维度=一二级业务分类_一二三四级部门（缺位补空段） | ParamUtil.buildUserStatType / buildActivityStatType | 高 |
| BR-BOARD-46 | ➕ HTTP 出参统一包装：非 ResultDTO 返回值被全局通知包成 ResultDTO；业务/参数/绑定异常转为 success=false+消息，未知异常记错误日志返回"未知异常" | JsonWrapperAdvice.beforeBodyWriteInternal / handleException | 高 |

## DUCC 动态配置/降级开关索引

| 开关/配置 | 作用 | 默认值 | 关联规则 |
|-----------|------|--------|---------|
| adminErps | 管理员后门白名单，放行 DataAuthController/ToolController | 无 | BR-BOARD-12 |
| activityMonitorDegrade | 活动监控降级，=1 返回空 | 0 | BR-BOARD-14 |
| AuditDeadline | 活动开始前 X 天未审批视为临期 | 3 | BR-BOARD-18 |
| whiteActivityId | "已到开始未审批"免提醒活动 ID | 无 | BR-BOARD-19 |
| deleteStatData | 删历史数据总开关，=1 开 | 0 | BR-BOARD-34 |
| statDataSaveDays / PerCount / PerSleep | 保留天数 / 每批条数 / 批间隔毫秒 | 365 / 100 / 100 | BR-BOARD-34 |
| 任务 enable 开关 | jpos.board.task.<task>.enable=true 才执行 | — | BR-BOARD-38 |
