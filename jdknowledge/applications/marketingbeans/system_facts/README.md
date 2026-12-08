# marketingbeans system_facts

> P2 已从 `~/jd-repos/marketingbeans` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `finance`
- source_path: `~/jd-repos/marketingbeans`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`
## [TRD-批次3-marketingbeans]

- TRD-批次3覆盖H/I消费侧营销豆：取消订单退豆、回滚新架构中的营销豆改造、退款退豆顺序优化、逆向过期流水展示、逆向任务阻塞排查。
- TRD-批次3来源分层：2026年营销豆TRD直接作为新鲜事实；2025年取消订单退豆只写入已能对应到当前营销豆任务/DAO/接口的事实。
- TRD-批次3核心边界：本仓负责营销豆逆向退款、退货冲正、过期流水/即将过期金额计算和回滚任务状态推进。
- TRD-批次3非归属边界：普通豆核心TCC空回滚归jingbean-core，B商场扣豆归jifen-soa，抵扣规则计算归bean-deduction-rule。
- TRD-批次3资料质量：TRD-2026-H1-40源页面已标记不存在，TRD-2026-H2-21导出混入无关推卡PRD，均只在报告中记录不写为事实。

## [TRD-批次4-marketingbeans]

- TRD-批次4覆盖B域17篇：2025旧文12篇按源码grep校验，2026新文5篇作为新鲜事实直接沉淀。
- TRD-批次4核心边界：营销豆扣除台账、worker连接池、回滚/扣除积压、过期提速、13→12个月归档迁移均归本应用维护。
- TRD-2025-Q2-28营销豆回滚plus积分7篇已按“问题数据/系分优先，压测/上线方案补充”去重，不把同一积压问题重复写成多条规则。
- TRD-2026-H2-20明确迁移只调整marketing_bean与marketing_bean_detail保留窗口，外部TransactionDetail用户可见流水仍保持13个月。
- TRD-批次4老文若类名在~/jd-repos/marketingbeans无法定位，只在报告过期未写入清单保留，不进入本目录正文。

## [TRD-批次5-marketingbeans]

- TRD-批次5覆盖营销豆台账的洗豆承接、过期有效期、统计幂等、预警agent和死锁修复，来源横跨A/C/D/R/S/T六域。
- TRD-2026-H1过期推送按设计>上线>功能点>推送失败去重，保留策略配置、标签命中、旧任务兼容和AI外呼四类事实。
- TRD-2025-Q2/Q1死锁材料只写入已在marketingbeans定位到的回滚锁、统计幂等和非唯一索引风险，不把未定位类名写成代码事实。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [marketingbeans-R001] | 单用户营销豆消费回滚走异步任务处理，PRD 不能假设提交后同步完成 | business-rules.md#业务规则要点 | SingleMarketingConsumeRollbackAdapter.singleMarketingRollbackConsumeTaskHandle | 2026-11-02 |
| [marketingbeans-R002] | 回滚任务会记录营销活动退款/退货上下文，逆向需求必须保留原活动和原交易信息 | business-rules.md#业务规则要点 | SingleMarketingConsumeRollbackNewServiceImpl.buildMarketingRollbackConsumeTaskVo | 2026-11-02 |
| [marketingbeans-R003] | 最后一批处理包含过期、余额更新和缓存删除，批处理需求要写重试和最终一致性 | business-rules.md#业务规则要点 | SingleMarketingConsumeRollbackNewServiceImpl.doMarketingRollbackConsumeTaskLastBatch | 2026-11-02 |
| [marketingbeans-R004] | 已过期营销豆在回滚时会构造过期交易详情，不能简单按全额退回可用余额 | business-rules.md#业务规则要点 | SingleMarketingConsumeRollbackNewServiceImpl.buildExpiredTransactionDetail | 2026-11-02 |
| [marketingbeans-R005] | 普通豆过期查询经专门适配转换请求参数，营销豆系统会调用过期服务但不等于普通豆账本 | business-rules.md#业务规则要点 | JposExpireRpcServiceImpl.queryCommonPointsExpire | 2026-11-02 |
| [marketingbeans-R006] | 近 7 天过期豆大于阈值才触发短信通知，提醒类需求需要写阈值和触达窗口 | business-rules.md#业务规则要点 | ExpireNoticeTaskServiceImpl.executeTask | 2026-11-02 |
| [marketingbeans-R007] | 新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水和过期流水，不能把退款任务描述成只改单条流水 | business-rules.md#TRD-批次3-marketingbeans | SingleRefundTaskNewServiceImpl.doRefundTaskHandle | 2026-09-06 |
| [marketingbeans-R008] | 退款金额在未退回营销豆明细上逐条累加，取数顺序 id desc,create_time desc 实现有效期长先退（原 end_time desc,id 实现 bug 已修正） | business-rules.md#TRD-批次3-marketingbeans | SingleRefundTaskNewServiceImpl.calculateMarketingBeanExpiredAndIncomeAmount | 2026-11-02 |
| [marketingbeans-R009] | 新版退货冲正与退款任务同构，需要按未退回明细计算并写入冲正/过期金额，预期计算和实际退还必须同序 | business-rules.md#TRD-批次3-marketingbeans | SingleChargeBackTaskNewServiceImpl.doChargeBackTaskHandle | 2026-09-06 |
| [marketingbeans-R010] | A/B主路径分页查询以charge_back_status != 2过滤未全退批次，TRD要求排序落在SQL层而非Java页内排序 | business-rules.md#TRD-批次3-marketingbeans | MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanDetailByPage | 2026-09-06 |
| [marketingbeans-R011] | 预期过期金额计算使用同一未退回明细列表，必须与实际退还排序保持一致，避免前台展示与最终入账不一致 | business-rules.md#TRD-批次3-marketingbeans | MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanList | 2026-09-06 |
| [marketingbeans-R012] | 逆向过期流水查询先用子单定位父单，再计算已过期和即将过期营销豆金额 | business-rules.md#TRD-批次3-marketingbeans | ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail | 2026-09-06 |
| [marketingbeans-R013] | 扣豆接口性能排查确认用户统计日/月更新会走幂等记录、update失败再insert | business-rules.md#TRD-批次4-marketingbeans | UserStatisticsServiceImpl.insertOrUpdateUserStatistics | 2026-09-06 |
| [marketingbeans-R014] | 历史流水查询依赖历史库count能力，GetConnectionTimeoutException类问题会直接影响交易明细总数/分页展示，PRD需写明查询降级或重试口径 | business-rules.md#TRD-批次4-marketingbeans | HistoryDataDaoImpl.getCustomerTransDetailCount | 2026-09-06 |
| [marketingbeans-R015] | 营销豆扣除异步任务失败需保留任务可重试和告警闭环，不能把扣除链路描述为写入后同步完成 | business-rules.md#TRD-批次4-marketingbeans | ConsumeTaskServiceImpl.executeTask | 2026-09-06 |
| [marketingbeans-R016] | 并发扣减余额不匹配时SQL使用非法哨兵值触发Vitess回滚，这是防并发设计而非脏数据，排障PRD需避免误清洗该哨兵 | business-rules.md#TRD-批次4-marketingbeans | MarketingBeanMapper.updateBatchMarketingBean | 2026-09-06 |
| [marketingbeans-R017] | 手动迁移后门只迁startDbIndex对应单库，放量手册要求先白天验证8号库，再夜间交给03:00自动任务全量跑 | business-rules.md#TRD-批次4-marketingbeans | ToolContronller.marketBeanMigrate | 2026-09-06 |
| [marketingbeans-R018] | 13→12个月归档迁移需先写marketingbeanhis历史库再删主库，迁移期间按批次限流并允许急停 | business-rules.md#TRD-批次4-marketingbeans | MarketingBeanMigrateServiceImpl.migrateData | 2026-09-06 |
| [marketingbeans-R019] | 过期推送任务支持按开始日期、plusDays和库区间执行，2026策略改造要求读取高活/低活策略最大天数，无配置时兜底7天 | business-rules.md#TRD-批次5-marketingbeans | ExpireNoticeTaskServiceImpl.expireNoticeWithDay | 2026-09-06 |
| [marketingbeans-R020] | 营销豆回滚先按pin+父单号抢10秒分布式锁，抢锁失败返回重复/稍后重试，避免并发回滚继续依赖唯一键报错兜底 | business-rules.md#TRD-批次5-marketingbeans | ChargeBackServiceImpl.chargeBack | 2026-09-06 |
| [marketingbeans-R021] | 收支统计写入先以pin+uniqueId抢锁并插入幂等记录，再分别处理日/月统计，避免并发下非唯一索引更新放大死锁 | business-rules.md#TRD-批次5-marketingbeans | UserStatisticsServiceImpl.insertOrUpdateUserStatistics | 2026-09-06 |
| [marketingbeans-R022] | 营销豆过期任务按pin/date处理单用户过期批次，并生成扣减流水和过期任务结果，不能把过期视为纯查询 | business-rules.md#TRD-批次5-marketingbeans | SingleExpireTaskServiceImpl.singleExpireHandle | 2026-09-06 |
| [marketingbeans-R023] | 营销豆逆向先写异步退单任务，遇到transactionCode唯一冲突返回重复交易，避免重复退款扩大资损 | business-rules.md#TRD-批次5-marketingbeans | ChargeBackServiceImpl.reverseChargeback | 2026-09-06 |
| [marketingbeans-R024] | app英文版流水文案翻译调用多语言RPC，单次源文案不宜超过10条且源文案长度不超过50 | business-rules.md#TRD-批次6-marketingbeans | AppEnglishJsfServiceImpl.batchTranslate | 2026-09-06 |
| [marketingbeans-R025] | 常用豆池文案支持固定匹配和动态正则匹配，动态模板用捕获组替换英文文案 | business-rules.md#TRD-批次6-marketingbeans | EnglishMatchUtils.test02 | 2026-09-06 |
| [marketingbeans-R026] | 英文流水文案表按int_uservisibleinfo_0001到int_uservisibleinfo_0200分200张表，唯一键为pin+TransactionCode+language_type | business-rules.md#TRD-批次6-marketingbeans | TableGenerator.main | 2026-09-06 |
| [marketingbeans-R027] | TRD-2025-Q3-1 app英文版要求营销豆work监听binlake动账消息，获取积分流 | business-rules.md#TRD-批次6-marketingbeans | [无代码锚点,业务规则] | 2026-09-06 |
| [marketingbeans-R028] | 普通豆发放即设过期时间为发放次年最后一刻，营销豆按豆池配置天数 | business-rules.md#豆种有效期代码真相-marketingbeans | IncomeServiceImpl.setExpireDateAndAmount | 2026-11-02 |
| [marketingbeans-R029] | 退款退豆按原批次原有效期继承，已过期不退；降级兜底发180天；旧90天口径已废 | business-rules.md#豆种有效期代码真相-marketingbeans | SingleRefundTaskNewServiceImpl | 2026-11-02 |
| [marketingbeans-R030] | 退单校验在线明细对不上时自动回查历史库合并比对，归档拆库任务兜底通过不无限重试 | business-rules.md#代码同步2026-11-marketingbeans | SingleChargeBackTaskNewServiceImpl.checkChargeBackData | 2026-11-02 |
| [marketingbeans-R031] | 退款超发校验已退额在明细归档时在线+历史合并统计，防漏算多退；仅New冲正链路生效 | business-rules.md#代码同步2026-11-marketingbeans | SingleChargeBackTaskNewServiceImpl.queryRetiredMarketingAmount | 2026-11-02 |
| [marketingbeans-R032] | 退单计算命中归档且在线查空时应退余额全额计过期额，过期不发豆，三处过期额统计准确 | business-rules.md#代码同步2026-11-marketingbeans | SingleChargeBackTaskNewServiceImpl.calculateChargeBackTask | 2026-11-02 |
| [marketingbeans-R033] | 退款前预估过期数与真实退款同序遍历完整未退明细，长有效期批次只占额度不计入 | business-rules.md#代码同步2026-11-marketingbeans | ReverseMarketingExpireServiceImpl.calcExpiredMarketingBean | 2026-11-02 |
| [marketingbeans-R034] | 归档退款修数后门token验签+仅INIT任务+触发主链路重跑，锁由主链路负责 | business-rules.md#代码同步2026-11-marketingbeans | ToolContronller.repairChargeBackWithHis | 2026-11-02 |
| [marketingbeans-R035] | 营销豆发/扣/退/回滚入口的 transactionCode 上限由 UTF-8 100 字节改为 93 个 Java 字符，93 通过、94 拒绝；93 为 varchar(100) 预留最长 _origin/_target 7 字符，兼容 _BACK(5) 与 _EX(3)；拒绝日志补 reason/charLen/max 等诊断信息。 | business-rules.md#代码同步2026-12-08-marketingbeans | Constants.TRANSACTION_CODE_LENGTH_MAX | 2026-12-08 |
| [E001] | DeductionTaskStatus扣减/回滚任务状态 | data-model.md#状态枚举 | DeductionTaskStatus | 2026-11-02 |
| [E002] | MarketingTaskTableEnum任务分表与影子表 | data-model.md#状态枚举 | MarketingTaskTableEnum | 2026-11-02 |
| [E003] | MarketingTaskShadowTableEnum任务分表与影子表 | data-model.md#状态枚举 | MarketingTaskShadowTableEnum | 2026-11-02 |
| [E004] | DetailTypeEnum流水类型和处理结果 | data-model.md#状态枚举 | DetailTypeEnum | 2026-11-02 |
| [E005] | JposResultEn流水类型和处理结果 | data-model.md#状态枚举 | JposResultEn | 2026-11-02 |
