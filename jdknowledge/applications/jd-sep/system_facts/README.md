# jd-sep system_facts

> P2 已从 `~/jd-repos/jd-sep` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `sep`
- source_path: `~/jd-repos/jd-sep`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`
## [TRD-批次1-jd-sep]

- TRD批次1覆盖jd-sep在老积分商城/sepsoa中的活动商品提报、批量添加、取消兑换任务、ERP库存验资、PLUS配置和plus大促库存事实（来源:TRD-批次1-KL-54篇）。
- 2026年TRD直接写当前规则，2025及以前只写源码已验证规则或无代码锚点但已标注业务描述未代码确认的流程/数据事实（来源:TRD-批次1-分层策略）。
- 本批次将新架构fin-point-mall事实与老架构jd-sep职责拆开：jd-sep侧重点是活动/商品配置、sepsoa异步任务和老商城库存/权益适配（来源:TRD-2026-H1-5-取消兑换回滚标识）。
- 与point-shop-sep的通兑/积分账务事实不写成jd-sep主责，仅描述jd-sep调用或适配边界（来源:TRD-2026-H1-1-京豆商城设计）。
- 历史TRD未命中的类名已进入报告过期清单，不污染正文（来源:TRD-批次1-验收报告）。

## [TRD-批次5-jd-sep]

- TRD-批次5覆盖积分洗豆/挽单验资/用户中心并发三类补充事实，来源为A域2025-Q1洗豆文档与R域se_customer复盘。
- TRD-2025-Q1洗豆内容按资产侧归属到jd-sep：只记录兑换前验资、积分消费、异常回滚和用户行为幂等，不扩展到中台发豆账务。
- TRD-2026-H2-14 se_customer仅补充并发唯一键风险事实；业务字段以business_type+user_pin为边界，代码锚点已在jd-sep验证。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jd-sep-R001] | 兑换订单限制新开关按规则判断，PRD 涉及限制要明确走新/老规则 | business-rules.md#业务规则要点 | ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRule | 2026-11-02 |
| [jd-sep-R002] | 老限制开关仍存在，兼容需求不能只看新链路 | business-rules.md#业务规则要点 | ApiSwitchNewExchangeOrderLimitService.valitedExchangeOrderLimitSwitchRuleOld | 2026-11-02 |
| [jd-sep-R003] | 商家侧取消兑换是独立能力，需写取消条件和后续积分/库存处理 | business-rules.md#业务规则要点 | SepShopExchangeServiceImpl.cancelExchange | 2026-11-02 |
| [jd-sep-R004] | 提交兑换按业务类型和活动商品等规则分流新老链路 | business-rules.md#业务规则要点 | ExchangeWareHandler.checkSwitchRule | 2026-11-02 |
| [jd-sep-R005] | 部分业务组支持取消不退库存，取消需求必须写库存归还口径 | business-rules.md#业务规则要点 | ShopHandlerUtilService.checkBusinessCancelNotRollbackStock | 2026-11-02 |
| [jd-sep-R006] | 积分消费回滚通过积分操作服务，非京豆积分不能直接按京豆回滚写 | business-rules.md#业务规则要点 | SepShopScoreOperateServiceImpl.consumeRollBackScore | 2026-11-02 |
| [jd-sep-R007] | 京豆商城提报批量添加活动商品时接收促销成本分摊和京豆成本分摊属性，校验通过后落库 | business-rules.md#TRD-批次1-jd-sep | ActivityWareBathAddService.bathAddActivityWare | 2026-09-06 |
| [jd-sep-R008] | 活动商品成本分摊信息需同步到缓存，供新架构下单读取和透传 | business-rules.md#TRD-批次1-jd-sep | ActivityWareBathAddServiceImpl.bathAddActivityWare | 2026-09-06 |
| [jd-sep-R009] | 开启每日兑换时间段后，shop端创建活动需写入enable_daily_exchange_time和daily_exchange_time_slots | business-rules.md#TRD-批次1-jd-sep | ActivityMapper | 2026-09-06 |
| [jd-sep-R010] | 租户维度维护是否开启每日兑换时间段和是否跳过sku来源校验 | business-rules.md#TRD-批次1-jd-sep | BusinessMapper | 2026-09-06 |
| [jd-sep-R011] | sepsoa取消兑换入参新增rollbackType，异步任务通过taskData向mall透传该字段 | business-rules.md#TRD-批次1-jd-sep | CancelExchangeHandler | 2026-09-06 |
| [jd-sep-R012] | ERP订单库存验资调用AreaStockStateExport.queryAreaStockStateGlobal判断有货状态 | business-rules.md#TRD-批次1-jd-sep | AreaValidateServiceImpl | 2026-09-06 |
| [jd-sep-R013] | 活动商品表读写promo_cost_detail、jingbean_cost_detail和开关字段，提报与缓存同步不能漏字段 | business-rules.md#TRD-批次1-jd-sep | ActivityWareMapper | 2026-09-06 |
| [jd-sep-R014] | 老后台批量添加活动商品入口仍存在，PLUS大促动态新增库存/商品配置需求需走后台批量能力边界 | business-rules.md#TRD-批次1-jd-sep | ActivityController.doBatchAddActivityWare | 2026-09-06 |
| [jd-sep-R015] | 商城批量黑名单/限制类管理由sepsoa服务承接，需求需与活动商品配置分开描述 | business-rules.md#TRD-批次1-jd-sep | SepShopExchangeManageServiceImpl.batchAddBlacklist | 2026-09-06 |
| [jd-sep-R016] | 老积分商城资产回滚存在第三方积分回滚入口，取消/退积分需求需说明回滚失败处理 | business-rules.md#TRD-批次1-jd-sep | DataWalletServiceImpl.rollBackScore | 2026-09-06 |
| [jd-sep-R017] | 青绿/外部积分回滚按业务、兑换单和积分类型执行，异业迁移PRD需写明业务组与积分类型 | business-rules.md#TRD-批次1-jd-sep | JdGreenScoreServiceImpl.rollBackScore | 2026-09-06 |
| [jd-sep-R018] | 活动商品新增/更新失败会记录失败日志，提报类PRD需写清失败提示和重试边界 | business-rules.md#TRD-批次1-jd-sep | ActivityWareBathAddServiceImpl.mergeWare | 2026-09-06 |
| [jd-sep-R019] | 积分兑京豆/挽单前需要按业务身份计算并校验用户可用积分，验资不足不能进入后续兑换链路 | business-rules.md#TRD-批次5-jd-sep | ExchangeCheckUserScoreBalanceExtJdGreenVertService.checkUserScoreBalance | 2026-09-06 |
| [jd-sep-R020] | 资产侧兑换执行积分消费时必须保留业务入参和用户维度，不能把扣积分与发京豆写成一个不可拆的动作 | business-rules.md#TRD-批次5-jd-sep | ExchangeConsumeUserScoreExtJdGreenVertService.consumeUserScore | 2026-09-06 |
| [jd-sep-R021] | 用户中心下线后的se_customer写入存在先查后插并发窗口，新增或改造用户行为记录时应采用原子upsert或容忍唯一键冲突 | business-rules.md#TRD-批次5-jd-sep | UserBehaviorServiceImpl.consumeMessage | 2026-09-06 |
| [jd-sep-R022] | 首航/业务线过期提醒需先计算待提醒用户和过期积分，批量任务异常不能阻断其他业务类型继续处理 | business-rules.md#TRD-批次5-jd-sep | ComputeScoreExpiredUserWorker.doWorker | 2026-09-06 |
| [jd-sep-R023] | 过期提醒短信按业务配置分页发送，并记录成功/失败统计，PRD需写明失败重试和阈值口径 | business-rules.md#TRD-批次5-jd-sep | SendScoreExpiredNoticeSmsWorker.doBusiness | 2026-09-06 |
| [jd-sep-R024] | 活动月/年限购仅plus业务组可配且重置周期格式与类型强校验 | business-rules.md#代码同步2026-11-jd-sep | ShopHandlerUtilService.checkActivityLimitResetCycle | 2026-11-02 |
| [jd-sep-R025] | 月/年限购按重置周期起始时刻生成周期key，子活动共享父活动限购 | business-rules.md#代码同步2026-11-jd-sep | ActivityServiceImpl.getActivityLimitKey | 2026-11-02 |
| [jd-sep-R026] | 月/年限购取消回滚不受当日判断限制，与每日限购回滚口径不同 | business-rules.md#代码同步2026-11-jd-sep | LimitCacheRollBackHandler.activityLimitRollback | 2026-11-02 |
| [jd-sep-R027] | 补充：重复提交检查移到活动、商品、补充时间窗等业务校验之后，避免非法参数消耗防重标识，修正后重提不再被误判为重复。 | business-rules.md#代码同步2026-11-jd-sep | ActivityWareInventoryJobBatchAddHandler.doProcess | 2026-12-08 |
| [jd-sep-R028] | 追加任务批量撤销仅撤未执行任务，撤0条返回计数不报错 | business-rules.md#代码同步2026-11-jd-sep | ActivityWareInventoryJobBatchCancelHandler.doProcess | 2026-11-02 |
| [jd-sep-R029] | 补充执行结果页可按 Processing/Success/Fail 状态过滤，空值查全部，其他值显式报参数错误；SQL 总数与列表使用同一状态条件。 | business-rules.md#代码同步2026-11-jd-sep | ActivityWareInventoryJobResultPageHandler.doProcess | 2026-12-08 |
| [jd-sep-R030] | 批量选品查询单次最多100个、只返回正常活动商品并给可追加数量 | business-rules.md#代码同步2026-11-jd-sep | ActivityWareQueryWareForBatchHandler.doProcess | 2026-11-02 |
| [jd-sep-R031] | 追加任务执行支持回扫窗口且活动/活动商品不可兑换时置失败跳过 | business-rules.md#代码同步2026-11-jd-sep | ActivityWareInventoryServiceImpl.doBusiness | 2026-11-02 |
| [jd-sep-R032] | 兑换设备信息透传新增IP字段与eid并列 | business-rules.md#代码同步2026-11-jd-sep | ExchangeController.submitExchangeOrder | 2026-11-02 |
| [jd-sep-R033] | 兑换资格新增企业购用户专用校验与错误文案 | business-rules.md#代码同步2026-11-jd-sep | OutSepServiceImpl.submitExchangeOrder | 2026-11-02 |
| [jd-sep-R034] | 用户中心功能DUCC开关统一控制下单取消行为记录 | business-rules.md#代码同步2026-11-jd-sep | SepConfig.isEnableUserCenter | 2026-11-02 |
| [jd-sep-R035] | 手动发分支持指定有效期（1-365天），白名单店铺默认180天 | business-rules.md#代码同步2026-11-jd-sep | ScoreChangeStaController.manualOperationScore | 2026-11-02 |
| [jd-sep-R036] | shop端UI组件可见性由后端接口按业务组/白名单统一下发 | business-rules.md#代码同步2026-11-jd-sep | UIComponentConfigHandler.doProcess | 2026-11-02 |
| [jd-sep-R037] | 京豆成本分摊按业务组差异化：京豆通两方、B+三方加基准金额校验 | business-rules.md#代码同步2026-11-jd-sep | JinBeanCostDetailParser.parseJingBeanCostDetailAndSumJingBeanAmount | 2026-11-02 |
| [jd-sep-R038] | 业务信息透出促销防风控删除白名单标记，京豆通默认不可风控删 | business-rules.md#代码同步2026-11-jd-sep | ShopHandlerUtilService.copyBusinessProperties | 2026-11-02 |
| [jd-sep-R039] | shop端敏感操作三路径权限校验与DUCC降级开关 | business-rules.md#代码同步2026-11-jd-sep | BaseController.checkAuth | 2026-11-02 |
| [jd-sep-R040] | 定时追加库存支持单条失败重试：仅 Fail→Processing 的条件更新抢到执行权才复用补库存链路；未抢到返回 retried=false；异常或商品/活动不满足时回写 Fail、actualStock=0 和最新原因，避免停留 Processing。 | business-rules.md#代码同步2026-12-08-jd-sep | ActivityWareInventoryServiceImpl.retryStockJob | 2026-12-08 |
| [jd-sep-R041] | 活动商品 ES 同步按 activityId+wareBusinessId+yn 在一批消息内保留最后一条；保存采用 retryOnConflict=10、detectNoop=true，版本冲突按幂等成功返回且不阻塞消费。 | events.md#代码同步2026-12-08-jd-sep | ActivityWareEsSyncHandler.onMessage | 2026-12-08 |
| [jd-sep-R042] | 管理端新增积压 Saga 查询与单事务手动恢复代理：查询默认 10 条、最大 50 条，支持积压分钟数/事务类型/兑换单及游标；恢复只传 txId 给 fin-point-mall，jd-sep 不实现恢复策略。 | capabilities.md#代码同步2026-12-08-jd-sep | ExchangeOrderRecoveryController | 2026-12-08 |
| [jd-sep-R043] | 老链路通下下单同样新增库存域 canLocateQqdSite=0，覆盖全业务组/订单类型；can.locate.qqd.site.enable 默认 true，关闭则不构建库存域参数。 | business-rules.md#代码同步2026-12-08-jd-sep | JdPaasSubmitOrderServiceImpl.addStockParam | 2026-12-08 |
| [jd-sep-R044] | 活动商品人群包开关三态：未传不改 extInfo，开启原样保留，明确关闭时仅删除 exchangeRestriction 并以空 Map 覆盖清列；其他扩展键保留。API ActivityWare 增加 extInfo 以透出该配置。 | business-rules.md#代码同步2026-12-08-jd-sep | ShopHandlerUtilService.cleanExtInfoOnRestrictionOff | 2026-12-08 |
| [jd-sep-R045] | 通用商品分页列表 pageSize 超过 50 直接报“分页大小不支持”；批量转换按 businessType+categoryId 做类目缓存，避免同类目重复查询。 | business-rules.md#代码同步2026-12-08-jd-sep | WareCommonQueryListHandler.checkParam/doProcess | 2026-12-08 |
| [E001] | Order兑换订单状态 | data-model.md#状态枚举 | Order | 2026-11-02 |
| [E002] | MixPayRollbackEnum混合支付回滚状态 | data-model.md#状态枚举 | MixPayRollbackEnum | 2026-11-02 |
| [E003] | ResponseCodeEnum请求结果 | data-model.md#状态枚举 | ResponseCodeEnum | 2026-11-02 |
| [E004] | RequestResultEnum请求结果 | data-model.md#状态枚举 | RequestResultEnum | 2026-11-02 |
