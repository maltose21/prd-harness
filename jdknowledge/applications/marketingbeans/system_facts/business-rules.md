# marketingbeans business-rules

> 每条规则锚点均来自 `~/jd-repos/marketingbeans` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [marketingbeans-R001] `SingleMarketingConsumeRollbackAdapter.singleMarketingRollbackConsumeTaskHandle`：单用户营销豆消费回滚走异步任务处理，PRD 不能假设提交后同步完成(last_verified:2026-11-02)。
- [marketingbeans-R002] `SingleMarketingConsumeRollbackNewServiceImpl.buildMarketingRollbackConsumeTaskVo`：回滚任务会记录营销活动退款/退货上下文，逆向需求必须保留原活动和原交易信息(last_verified:2026-11-02)。
- [marketingbeans-R003] `SingleMarketingConsumeRollbackNewServiceImpl.doMarketingRollbackConsumeTaskLastBatch`：最后一批处理包含过期、余额更新和缓存删除，批处理需求要写重试和最终一致性(last_verified:2026-11-02)。
- [marketingbeans-R004] `SingleMarketingConsumeRollbackNewServiceImpl.buildExpiredTransactionDetail`：已过期营销豆在回滚时会构造过期交易详情，不能简单按全额退回可用余额(last_verified:2026-11-02)。
- [marketingbeans-R005] `JposExpireRpcServiceImpl.queryCommonPointsExpire`：普通豆过期查询经专门适配转换请求参数，营销豆系统会调用过期服务但不等于普通豆账本(last_verified:2026-11-02)。
- [marketingbeans-R006] `ExpireNoticeTaskServiceImpl.executeTask`：近 7 天过期豆大于阈值才触发短信通知，提醒类需求需要写阈值和触达窗口(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
## [TRD-批次3-marketingbeans]

- [marketingbeans-R007] `SingleRefundTaskNewServiceImpl.doRefundTaskHandle`：新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水和过期流水，不能把退款任务描述成只改单条流水(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证SingleRefundTaskNewServiceImpl.doRefundTaskHandle,last_verified:2026-09-06)。
- [marketingbeans-R008] `SingleRefundTaskNewServiceImpl.calculateMarketingBeanExpiredAndIncomeAmount`：退款金额在未退回营销豆明细上逐条累加，取数顺序为`id desc,create_time desc`（id 递增≈有效期由长到短，实现"有效期长先退"；原`end_time desc,id`实现有 bug，desc 只作用于 create_time，2026-11 已修正）(来源:TRD-2026-H2-18-退款退豆顺序优化+代码同步2026-11,代码已验证SingleRefundTaskNewServiceImpl.calculateMarketingBeanExpiredAndIncomeAmount,last_verified:2026-11-02)。
- [marketingbeans-R009] `SingleChargeBackTaskNewServiceImpl.doChargeBackTaskHandle`：新版退货冲正与退款任务同构，需要按未退回明细计算并写入冲正/过期金额，预期计算和实际退还必须同序(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证SingleChargeBackTaskNewServiceImpl.doChargeBackTaskHandle,last_verified:2026-09-06)。
- [marketingbeans-R010] `MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanDetailByPage`：A/B主路径分页查询以`charge_back_status != 2`过滤未全退批次，TRD要求排序落在SQL层而非Java页内排序(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanDetailByPage,last_verified:2026-09-06)。
- [marketingbeans-R011] `MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanList`：预期过期金额计算使用同一未退回明细列表，必须与实际退还排序保持一致，避免前台展示与最终入账不一致(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanList,last_verified:2026-09-06)。
- [marketingbeans-R012] `ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail`：逆向过期流水查询先用子单定位父单，再计算已过期和即将过期营销豆金额；接口缺参或过期时间非法会返回失败(来源:TRD-2025-Q2-4-取消订单虚拟资产退回,代码已验证ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail,last_verified:2026-09-06)。

## [TRD-批次4-marketingbeans]

- [marketingbeans-R013] `UserStatisticsServiceImpl.insertOrUpdateUserStatistics`：扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert；该死锁是旁路统计链路，不应被写成marketing_detail_task插入超时根因(来源:TRD-2025-Q1-04-扣豆接口性能排查,代码已验证UserStatisticsServiceImpl.insertOrUpdateUserStatistics,last_verified:2026-09-06)。
- [marketingbeans-R014] `HistoryDataDaoImpl.getCustomerTransDetailCount`：历史流水查询依赖历史库count能力，GetConnectionTimeoutException类问题会直接影响交易明细总数/分页展示，PRD需写明查询降级或重试口径(来源:TRD-2025-Q1-16-台账连接超时,代码已验证HistoryDataDaoImpl.getCustomerTransDetailCount,last_verified:2026-09-06)。
- [marketingbeans-R015] `ConsumeTaskServiceImpl.executeTask`：营销豆扣除异步任务失败需保留任务可重试和告警闭环，不能把扣除链路描述为写入后同步完成(来源:TRD-2025-Q4-单库扣除异常,代码已验证ConsumeTaskServiceImpl.executeTask,last_verified:2026-09-06)。
- [marketingbeans-R016] `MarketingBeanMapper.updateBatchMarketingBean`：并发扣减余额不匹配时SQL使用非法哨兵值触发Vitess回滚，这是防并发设计而非脏数据，排障PRD需避免误清洗该哨兵(来源:TRD-2025-Q4-单库扣除异常,代码已验证MarketingBeanMapper.updateBatchMarketingBean,last_verified:2026-09-06)。
- [marketingbeans-R017] `ToolContronller.marketBeanMigrate`：手动迁移后门只迁startDbIndex对应单库，放量手册要求先白天验证8号库，再夜间交给03:00自动任务全量跑(来源:TRD-2026-H2-20-迁移放量手册,代码已验证ToolContronller.marketBeanMigrate,last_verified:2026-09-06)。
- [marketingbeans-R018] `MarketingBeanMigrateServiceImpl.migrateData`：13→12个月归档迁移需先写marketingbeanhis历史库再删主库，迁移期间按批次限流并允许急停(来源:TRD-2026-H2-20-迁移死锁分析,代码已验证MarketingBeanMigrateServiceImpl.migrateData,last_verified:2026-09-06)。

## [TRD-批次5-marketingbeans]

- [marketingbeans-R019] `ExpireNoticeTaskServiceImpl.expireNoticeWithDay`:过期推送任务支持按开始日期、plusDays和库区间执行，2026策略改造要求读取高活/低活策略最大天数，无配置时兜底7天(来源:TRD-2026-H1-16-过期推送上线/功能点,代码已验证ExpireNoticeTaskServiceImpl.expireNoticeWithDay,last_verified:2026-09-06)。
- [marketingbeans-R020] `ChargeBackServiceImpl.chargeBack`:营销豆回滚先按pin+父单号抢10秒分布式锁，抢锁失败返回重复/稍后重试，避免并发回滚继续依赖唯一键报错兜底(来源:TRD-2025-Q1-26-死锁问题上线方案,代码已验证ChargeBackServiceImpl.chargeBack,last_verified:2026-09-06)。
- [marketingbeans-R021] `UserStatisticsServiceImpl.insertOrUpdateUserStatistics`:收支统计写入先以pin+uniqueId抢锁并插入幂等记录，再分别处理日/月统计，避免并发下非唯一索引更新放大死锁(来源:TRD-2025-Q2-35-非唯一索引更新死锁,代码已验证UserStatisticsServiceImpl.insertOrUpdateUserStatistics,last_verified:2026-09-06)。
- [marketingbeans-R022] `SingleExpireTaskServiceImpl.singleExpireHandle`:营销豆过期任务按pin/date处理单用户过期批次，并生成扣减流水和过期任务结果，不能把过期视为纯查询(来源:TRD-2025-Q2-28-过期worker,代码已验证SingleExpireTaskServiceImpl.singleExpireHandle,last_verified:2026-09-06)。
- [marketingbeans-R023] `ChargeBackServiceImpl.reverseChargeback`:营销豆逆向先写异步退单任务，遇到transactionCode唯一冲突返回重复交易，避免重复退款扩大资损(来源:TRD-2025-Q1-26-死锁问题上线方案,代码已验证ChargeBackServiceImpl.reverseChargeback,last_verified:2026-09-06)。

## [TRD-批次6-marketingbeans]

- [marketingbeans-R024] `AppEnglishJsfServiceImpl.batchTranslate`：app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条且源文案长度不超过50；翻译失败返回空或抛异常，PRD需写降级文案策略(来源:TRD-2025-Q3-1-app英文版上线,代码已验证AppEnglishJsfServiceImpl.batchTranslate,last_verified:2026-09-06)。
- [marketingbeans-R025] `EnglishMatchUtils.test02`：常用豆池文案支持固定匹配和动态正则匹配，动态模板用捕获组替换英文文案；英文版需求不能只配置中文样例，必须给出英文模板和替换个数(来源:TRD-2025-Q3-1-app英文版常用豆池文案,代码已验证EnglishMatchUtils,last_verified:2026-09-06)。
- [marketingbeans-R026] `TableGenerator.main`：英文流水文案表按`int_uservisibleinfo_0001`到`int_uservisibleinfo_0200`分200张表，唯一键为`pin+TransactionCode+language_type`；补写/重放时必须保持同一交易、同一语言幂等(来源:TRD-2025-Q3-1-app英文版其他资料,代码已验证TableGenerator,last_verified:2026-09-06)。
- [marketingbeans-R027] TRD-2025-Q3-1 app英文版要求营销豆work监听binlake动账消息，获取积分流水文案后调用翻译接口并写入语言表；未翻译完成时，查询端不能承诺英文文案同步可见(来源:TRD-2025-Q3-1-app英文版上线,业务描述未代码确认,last_verified:2026-09-06)。

## [豆种有效期代码真相-marketingbeans]

- [marketingbeans-R028] `IncomeServiceImpl.setExpireDateAndAmount`：普通豆发放时即设过期时间为发放次年最后一刻（`endTime=DateUtil.getNextYear(date)`），不是"无有效期"；营销豆按豆池配置天数（`addDayLastSecond`）；2026-11 重构后该逻辑从 buildCustomerDetail 迁入本方法，口径不变(last_verified:2026-11-02)。
- [marketingbeans-R029] `SingleRefundTaskNewServiceImpl`（113/327行）：退款退豆按原营销豆批次原有效期继承（`buildOldRefundMarketingBeanDetail` 的 `setEndTime(oldBeanDetail.getEndTime())`），已过期不退；降级兜底（开关/找不到原流水）发 180 天。旧"重算 90 天"口径已废，代码无 90 天逻辑(last_verified:2026-11-02)。

## [代码同步2026-11-marketingbeans]

- [marketingbeans-R030] `SingleChargeBackTaskNewServiceImpl.checkChargeBackData`：退单任务校验阶段在线消费明细汇总与主流水不一致时，自动回查历史库（已归档明细）合并后再比对，归档拆库任务可自动兜底通过，不再无限重试；PRD 写退单链路时须包含"明细归档后在线查不全"的兜底口径(last_verified:2026-11-02)。
- [marketingbeans-R031] `SingleChargeBackTaskNewServiceImpl.queryRetiredMarketingAmount`：退款超发校验的"已退额"在明细被归档时需在线表+历史库合并统计（archived 信号为 true 才补查历史库，正常单子零历史库开销），否则漏算已退额导致超发校验失效多退；在线表 SQL 带 ifnull 防全量归档空集 NPE。仅 New 冲正链路生效，老链路/退款链路仍只查在线表(last_verified:2026-11-02)。
- [marketingbeans-R032] `SingleChargeBackTaskNewServiceImpl.calculateChargeBackTask`：退单计算阶段在线未退明细查空且命中归档（archived=true）时，应退余额全额计入过期额 expiredAmount（过期不发豆），保证 charge_back_task/charge_back_detail/MQ 三处过期额统计准确；整批归档一批到位，部分归档由两批处理自愈(last_verified:2026-11-02)。
- [marketingbeans-R033] `ReverseMarketingExpireServiceImpl.calcExpiredMarketingBean`：退款前预估过期数须与真实退款选中相同批次——遍历完整未退明细（与真实退款同序，长有效期批次只占额度不计入即将过期），保证前台展示的已过期/即将过期金额与最终入账一致，不再系统性高估 soonExpiredAmount(last_verified:2026-11-02)。
- [marketingbeans-R034] `ToolContronller.repairChargeBackWithHis`：归档退款修数后门按固定 token 验签，仅处理 status=INIT 的退单任务，触发主链路重跑（分布式锁由主链路内部负责，后门不加锁防互锁）；PRD 涉及归档退单卡单修数时应以此入口为口径，不新增旁路退款逻辑(last_verified:2026-11-02)。

## [代码同步2026-12-08-marketingbeans]

- [marketingbeans-R035] `Constants.TRANSACTION_CODE_LENGTH_MAX`：营销豆发/扣/退/回滚入口的 transactionCode 上限由 UTF-8 100 字节改为 93 个 Java 字符，93 通过、94 拒绝；93 为 varchar(100) 预留最长 _origin/_target 7 字符，兼容 _BACK(5) 与 _EX(3)；拒绝日志补 reason/charLen/max 等诊断信息。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:10fea262e5793ade09c6af769cc4635abf0c7273;代码证据:marketingbeans:marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/Constants.java:76#Constants.TRANSACTION_CODE_LENGTH_MAX；marketingbeans:marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:637#IncomeServiceImpl.isIllegalParameters,last_verified:2026-12-08)。
