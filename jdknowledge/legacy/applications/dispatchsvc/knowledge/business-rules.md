# dispatchsvc 业务规则（权威正文）

> 本文件为 BR 权威副本（applications 代码真相层）。来源：源码逐文件确认（~/jd-repos/dispatchsvc）+ docs/training/arch-analysis/18-dispatchsvc.md §4 交叉核对（2026-06 重核）。
> BR ID 前缀 **BR-DSP-**（dispatchsvc 专属，不与 BR-INC/CSM/BAL/POP/ACT 等冲突）。
> 全文业务语言为主；**锚点列写 ClassName.method（内部源引用，不写行号——行号会随代码漂移）**，PRD 输出不出现技术名。
> 重点（任务指定）：**商业化_豆池报警 job2** —— 见"豆池发放阈值预警"组（BR-DSP-001~005）。

## 豆池发放阈值预警（本仓分析重点）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-001 | 豆池预警 Job 只扫描"进行中(activity_status=ONGOING=1)"的活动规则；未进行(0)/已结束(-1)/停止(-2)的不预警（扫描 SQL 固定按 ONGOING 值过滤） | WarningActivityTask.executeTask; ActivityRuleMapper.queryOnGoingActivity | 高 |
| BR-DSP-002 | 豆池预警默认只处理"7鲜"站点（site=BU.JD_7FRESH，可经 setter 覆盖）；代码注释明示原因是"防止 7鲜配置的短信 token 被其他站点占用"，其他站点需单独配置后处理 | WarningActivityTask.site; QueryActivityRuleParam.of | 高 |
| BR-DSP-003 | **豆池阈值是否达到的判定与短信报警动作不在本仓**：本仓仅把进行中规则逐条复制为规则VO，派发给下游台账服务（marketingbeans 的活动预警服务）由其判断+报警，本仓不持有阈值算法 | WarningActivityTask.handle → ActivityWarningTaskService.handleSingleTask | 高 |
| BR-DSP-004 | 发放阈值数量随活动规则透传（issue_threshold_number 字段），本仓不做数值比较，只搬运给下游 | ActivityRule.issueThresholdNumber; ActivityRuleMapper.queryOnGoingActivity | 高 |
| BR-DSP-005 | 预警 Job 单条规则处理失败被 try/catch 隔离，只记录该 rule id 错误日志，不中断整批扫描 | WarningActivityTask.handle | 高 |

## 全表巡检扫描机制

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-006 | 全表巡检统一用"按主键 ID 从最大值向下分段扫描"，每段默认 200 条（DEFAULT_PAGE_SIZE）；段大小有下限 10（MIN_RANGE_SIZE），配置小于 10 时强制取 10。空段跳过 callback。预警 Job、状态流转 Job、行级比对 Job 共用此扫描器 | RangedScanUtil.doLoopScan; CommonConstants.DEFAULT_PAGE_SIZE | 高 |

## 活动规则状态自动流转

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-007 | 活动规则状态自动流转判定：到期（end_date<now）且仍为进行中(1)→应置"已结束(-1)"；已到开始（start_date<now）且仍为未进行(0/CREATED)→应置"进行中(1)"。停止态(-2)不在 WHERE 覆盖范围，人工停止后不再自动流转 | ActivityRuleMapper.queryUnreasonableStatusActivity | 高 |
| BR-DSP-008 | 目标状态值由扫描 SQL 内 CASE 直接算出（CREATED→ONGOING，否则→FINISHED），dispatchsvc 仅把算好的目标状态委托 jpos 中间件落库（按 business_id 更新），**本仓不直接 UPDATE 活动状态** | ActivityRuleMapper.queryUnreasonableStatusActivity; ActivityRuleStatusTask.handle → ActivityRuleJsfFacade.updateActivityRuleStatus | 高 |

## 调度开关（总开关）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-009 | **所有定时 Job 的 Quartz 触发器当前全部被注释关闭**（scheduler 的 triggers 列表为空），即豆池预警/状态流转/对账/行级比对/backAmount 修正/冻结码清理/数据删除 Job 目前不由 Quartz 自动触发，仅 binlog 实时同步链路在线 | spring-config-service.xml（scheduler triggers 列表注释空） | 高 |
| BR-DSP-010 | 各 Job 注释态 cron（仅为预期排程，非实际生效）：豆池预警每天 10:00、状态流转 12:00、账户余额对账 01:50(每日)、行级比对 01:50(每月1号)、冻结 backAmount 修正 03:50、使用 backAmount 修正 02:50、冻结码清理 04:50 | spring-config-service.xml（各 CronTriggerFactoryBean） | 高 |

## 京采豆/积分余额一致性对账

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-011 | 余额对账：京采豆聚合余额需 ×100 后取整(intValue)再转字符串，与积分余额字符串比较（京采豆以元/带小数存、积分以分存） | UserAccountsCompareTask.doCompare | 高 |
| BR-DSP-012 | 余额对账中 pin 一律 toLowerCase 后参与京采豆/积分两侧查询与比较（代码注释"京采豆区分大小写"，统一小写归一） | UserAccountsCompareTask.doCompare; DBTableMapperConfig.getTableName | 高 |
| BR-DSP-013 | 余额对账/backAmount 修正仅针对积分种类 points_type=7（京采豆）的数据（查询 SQL 固定带 points_type=7） | UserAccountsCompareTask.queryJFen; CalculateBackAmountFrozenTask.reCalculateFrozenBackAmount; CalculateBackAmountUseTask.reCalculateUseBackAmount | 高 |
| BR-DSP-014 | 报警白名单：命中测试 pin（小写归一后）则跳过 UMP 报警。**两份硬编码白名单已漂移且未同步**：账户对账 Job 含 3 个 pin（"测试IT行业2""ZD-家电测试""testjingdou_220616"）；行级比对 Handler 仅含前 2 个（缺 testjingdou_220616） | UserAccountsCompareTask.umpAlarmIgnorePinList（3 pin）; CompareCommonHandler.umpAlarmIgnorePinList（2 pin） | 高 |
| BR-DSP-015 | 对账时京采豆侧或积分侧任一方账户缺失（查不到余额）即报警（"jcd is not exists" / "jifen is not exists"）并跳过该 pin | UserAccountsCompareTask.doCompare | 高 |
| BR-DSP-016 | 余额不一致触发 UMP businessAlarm（key=compareCommonHandler），报警内容携带 jcd/jifen 两侧值、pin、表名 | UserAccountsCompareTask.doCompare（Profiler.businessAlarm） | 高 |
| BR-DSP-017 | 对账 pin 来源可切换：queryPinType=1 从京采豆侧取（DISTINCT pin 单表查询）、=2 从积分侧取；代码 @Value 默认 1，**线上配置文件覆盖为 2**，来源表名 useraccounts | UserAccountsCompareTask.executeTask; dispatchsvc.properties(b2b.finance.query.pin.type=2) | 高 |
| BR-DSP-018 | 从积分侧取 pin 时：遍历 200 张分表(_0001~_0200) × 每个配置数据源，按 points_type=7 取 DISTINCT(Pin) 汇总（无去重，可能跨源重复） | UserAccountsCompareTask.queryPinFromJiFen | 高 |

## 数据行级全量比对

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-019 | 行级全量比对固定 5 张京采豆源表：用户扩展(b2b_rebate_bean_ext)、收支流水(b2b_rebate_detail_flow)、操作记录(b2b_rebate_operate)、售后单(b2b_rebate_afs_info)、账户聚合(b2b_rebate_cat_brand_aggregate)；逐表按 id 分段扫描后复用 binlog 拦截链+比对 handler | DataCompareTask.executeTask（TABLE_NAMES，task/jcd 包下） | 高 |
| BR-DSP-020 | 行级比对：按目标表唯一键查积分中台目标库；目标存在则忽略字段后逐字段 JSON 比对，不一致报警；目标不存在即报警"des data is not exists" | CompareCommonHandler.handle | 高 |
| BR-DSP-021 | 行级比对忽略易变/非业务字段：createdate、updatedate、create_date、update_date、version、businessbill1、businessid、callerid、extend_value、last_use_time、back_amount（这些字段差异不报警） | CompareCommonHandler.CMP_IGNORE_FIELDS | 高 |

## binlog 同步与拦截过滤

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-022 | binlog 数据版本过滤：行内若带 data_version 字段且其值不在配置白名单（线上=1,2）内，则丢弃不处理；不带该字段则放行 | BinLogDataVersionInterceptor.preHandle | 高 |
| BR-DSP-023 | binlog 数据类型过滤——操作记录表(b2b_rebate_operate)：仅迁移关注类型 MIG_TYPE ∈ {收入/预占/返还预占/使用/返还使用} 才处理，其余（拆单SPLIT、返还父单预占、售后）丢弃 | BinLogDataTypeInterceptor.preHandle; BeanOperateTypeEnum.MIG_TYPE | 高 |
| BR-DSP-024 | binlog 数据类型过滤——售后单表(b2b_rebate_afs_info)：仅归还状态 MIG_STATE ∈ {已冻结(2)/已扣除(5)} 且 return_type=0（扣的是豆）才处理，其余丢弃 | BinLogDataTypeInterceptor.preHandle; ReturnStateEnum.MIG_STATE | 高 |
| BR-DSP-025 | 售后单补充：按服务单(afs_service_id)+pin 翻页累加待退明细(bean_amount>0)，按"豆种_类目品牌"分组求和合并条目，校验"分组总额必须等于售后单 return_amount"，不等抛"金额不匹配异常" | BinLogAsfInfoInterceptor.preHandle; ErrorCodeEnum.BEAN_AMOUNT_NOT_MATCH_ERROR | 高 |
| BR-DSP-026 | 售后单释放(RELEASED)时源 return_amount 已被置 0，故取冻结时(beforeRows)的金额参与校验；**非冻结态(非FROZEN)额外补一条冻结(FROZEN)预占流水**（concurrent_version-1、back_amount=本金额），已扣除态(DEDUCTED_BEAN)再打 recordSource 标记 | BinLogAsfInfoInterceptor.preHandle | 高 |
| BR-DSP-027 | 操作记录补充：返还使用(RETURN_USE) 需按 pin+采购单+子采购单回查"使用(USE)"操作的京东单号作为原始交易号(origin_jd_order_id)；查不到父单抛"查询父单异常" | BinLogOperateInterceptor.fillOriginTransCode | 高 |
| BR-DSP-028 | 操作记录补充：收入(INCOME) 按运营源 operate_source 三分支回查发放子流水条数填入 sub_detail_num：①source=0 且 ext2 非空→按 pin+ext2 回查；②source=0 且 ext2 空→按 pin+jd_order_id+activity_id 回查；③source≠0→仅按 pin+activity_id 回查（忽略订单号）。查不到抛"查询父单异常" | BinLogOperateInterceptor.fillSubTransDetailCount | 高 |
| BR-DSP-029 | 同步入库为幂等 upsert：表配置为需查重(isNeedCheckExist)时，先按唯一键查存在则 UPDATE 否则 INSERT；UPDATE 的 WHERE 追加乐观锁条件 version<=新版本，防旧 binlog 消息覆盖新数据 | Binlog2DBCommonHandler.handle; TableMapper.getAppendWhere | 高 |
| BR-DSP-030 | 京采豆金额入积分库统一 ×100（元→分，BigDecimal 乘 100 取 intValue）：账户余额(Balance)、流水金额(Amount)、售后金额、back_amount 均按此换算 | DBTableMapperConfig（各 ColumnMapper 金额 Convertor） | 高 |
| BR-DSP-031 | binlog 同步到 ES（仅 user_info 表）：删除型变更(DELETE)走 deleteDocs，新增/更新走 updateIndexes；下游响应码非 0000(SUCCESS_CODE) 视为失败抛异常 | Binlog2EsMessageHandler.handle; CommonConstants.SUCCESS_CODE | 高 |
| BR-DSP-032 | 分库分表路由：表索引 = |hash(pin 小写)| % 200 + 1（表名后缀 _0001~_0200）；库索引 = |hash(pin 小写)| % (数据源数×200) / 200。pin 为空则回退原始表名 | DataSourceConfig.getDataSource; DBTableMapperConfig.getTableName | 高 |

## back_amount（已退金额）修正

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-033 | back_amount 修正（冻结）：对冻结扣豆流水(trans_type=2005)，重算已退额 = 同源(同 pin+account_no+origin_trans_code=本流水号) 的冻结回滚(2006)与冻结确认使用(2007) 的 ABS(Amount) 之和；与库值不符则 **实际执行 UPDATE**（此 Job 非 dry-run，对比 BR-DSP-038）。受 start/end 表索引范围参数控制（线上配置 1~1，仅扫第 1 张表） | CalculateBackAmountFrozenTask.reCalculateFrozenBackAmount; TransTypeEnum.FREEZE/CANCEL_FREEZE/FREEZE_USE | 高 |
| BR-DSP-034 | back_amount 修正（使用）：对冻结确认使用流水(trans_type=2007)，重算已退额 = 同源的取消冻结使用(2008) 的 ABS(Amount) 之和；不符则 **实际执行 UPDATE**。同受 start/end 范围参数控制 | CalculateBackAmountUseTask.reCalculateUseBackAmount; TransTypeEnum.CANCEL_FREEZE_USE | 高 |
| BR-DSP-035 | 售后单→积分流水的交易号/类型/金额按归还状态分流：已冻结(FROZEN)→冻结扣豆(2005)、已扣除(DEDUCTED_BEAN)→冻结售后使用(2009)且金额取负(×-100)、其他→冻结回滚(2006)。交易号(TransactionCode)按状态拼 afs_service_id 与 concurrent_version-1 | DBTableMapperConfig.buildTransDetailByAsfInfo | 高 |

## 数据修复 JSF（运维）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-036 | 数据修复查询接口仅允许 select 开头 SQL（小写判断），非 select 返回"error sql"；按 type=1/2 返回字符串/对象行（基础防写保护，仅作用于查询接口） | RepairDataImpl.queryData | 高 |
| BR-DSP-037 | RepairData JSF 当前以 alias="test" 暴露（疑测试别名，上线前需确认是否为生产正式别名） | spring-jsf.xml（repairDataJsf provider alias=test） | 中 |
| BR-DSP-042 | **数据修复的写接口无 select 防护**：updateUserBalance(改账户余额)、updateAfterBalance(改流水 after_balance)、updateCommon(改任意字段)、addData(插入行) 均按 pin 路由分片表后直接 UPDATE/INSERT（按 pin+Id 定位），仅做空值校验，无 SQL 类型限制；validFreezeOriginTransCode 查询限表索引 1~200 | RepairDataImpl.updateUserBalance/updateAfterBalance/updateCommon/addData/validFreezeOriginTransCode | 高 |

## 冻结流水清理（dry-run 态）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-038 | 冻结流水的 origin_trans_code 清理 Job 实际 UPDATE 被注释，仅打印将执行的 SQL（dry-run 态，扫 trans_type=2005 且 origin_trans_code 非空）；注意：与 BR-DSP-033/034 的 backAmount 修正 Job 不同，那两个是真执行 UPDATE | UpdateFreezeOriginTransCodeTask.updateFrozenOriginTransCode | 高 |

## 数据删除（破坏性维护 Job）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-041 | **数据删除 Job 会清空积分中台京采豆数据**：对 user_info / useraccounts / transactiondetail 三类表的全部 200 张分表(_0001~_0200) × 每个配置数据源，逐表执行 "delete ... where points_type=7"（实际执行 delete，非 dry-run）。当前 Quartz 触发器已注释关闭(BR-DSP-009)，仅可手动/重新启用触发——属高危迁移回滚/重置工具 | DeleteTask.executeTask; DeleteTask.doDelete | 高 |

## 同步入库幂等键与类型识别

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-043 | 同步幂等依赖**确定性唯一键**而非随机键：交易明细表唯一键 = 交易号(TransactionCode)+account_no+pin，其中 TransactionCode 由"操作类型码_业务单号(purchase_id/jd_order_id/ext 等)"确定性拼接生成（操作流水按 byJcbOperateType 映射，售后单按归还状态拼 afs_service_id）。同一源变更重放→同键→走 UPDATE 而非重复插入，构成同步幂等闸（不存在"幂等漏洞"） | DBTableMapperConfig.buildTransDetailByOperate/buildTransDetailByAsfInfo; ConvertorConfig.byJcbOperateType | 高 |
| BR-DSP-044 | 账户类型识别：京采豆账户写入积分库时，按源 bean_type 判 account_group——bean_type=8 → account_group=0，其余 → account_group=1（豆种到积分账户分组的二值映射） | DBTableMapperConfig.buildUserAccounts（bean_type→account_group Convertor） | 高 |

## binlog 路由、拦截链顺序与埋点

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method，不写行号） | 置信度 |
|----|------------------------------|------------------------------------|--------|
| BR-DSP-039 | binlog 解析后逐表名匹配 mapper（isSupport），一条变更可命中多个 mapper 分别**顺序**处理；用户数据链路：DB 同步 mapper 键源表 b2b_rebate_bean_ext（映射到目标 user_info 表），ES 同步 mapper 键源表 user_info，二者由不同源表触发、不在同一条 binlog 变更内共同命中（非并发，for 循环串行） | BinlogListener.onMessage; DbTableEnum; DBTableMapperConfig.buildUserInfos/buildUserInfo | 高 |
| BR-DSP-040 | UMP 拦截器对每条 binlog 注册埋点(key=binlog.表名)；afterCompletion 时若处理链抛异常则上报 functionError，无论成败都 registerInfoEnd | BinLogUmpInterceptor.preHandle/afterCompletion | 高 |
| BR-DSP-045 | binlog 前置拦截链顺序由 @Order 确定且固定：版本过滤(10) → 数据类型过滤(15) → UMP 埋点(20) → 售后单补充(30) → 操作记录补充(40)；行级比对 Job 复用同一条链 | BinLogDataVersionInterceptor / BinLogDataTypeInterceptor / BinLogUmpInterceptor / BinLogAsfInfoInterceptor / BinLogOperateInterceptor（@Order） | 高 |
| BR-DSP-046 | 实时消费当前**仅 b2bFinanceSync 一个 topic 在线**（京采豆财务同步）；另一 marketingBeanUserInfo(台账用户信息) topic 的消费者已在 JMQ 配置中注释关闭，故台账侧用户信息 binlog 目前不消费 | spring-config-jmq.xml（jmq:listener，marketingBeanUserInfo 注释） | 高 |

---

## 归属与边界说明

- **本仓是下游消费/同步方**：不持有发放/扣减/过期核心算法。豆池"是否达到发放阈值"的比较逻辑与短信发送在下游台账服务(marketingbeans 的活动预警服务)，本仓只到"派发"为止。[BR-DSP-003]
- **activity_rule 本仓 MyBatis 直管表但业务属主在活动域**：本仓只读扫描（预警）+ 委托 jpos 改状态，不定义规则/阈值。[BR-DSP-001/007/008]
- **jcb（京采豆源）/jingbean（积分中台）为表外仓**：本仓按映射读写，字段口径真相以各自属主仓为准。
- **bean-data/data-migration-bmall 是独立 SpringBoot 子应用**：商城京豆迁移（京喜/兑欧/一腾/青旅，非京采豆），不在本主 worker BR 范围（其内另有同名 DataCompareTask，勿与 BR-DSP-019 的 jcd 包混淆）。
- **高危/待确认项**：BR-DSP-037（test alias 是否生产正式别名，中置信度）；BR-DSP-041（数据删除 Job 为破坏性，依赖触发器关闭兜底）；BR-DSP-042（数据修复写接口无 SQL 防护）；BR-DSP-014（两份白名单漂移未同步）。
