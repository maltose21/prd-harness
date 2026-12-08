# BR 覆盖缺口台账（2026-07-09 全量摸排产出）

> **性质**：本文件登记「源码里存在、但 business-rules.md 未采到」的规则/分支/开关。来源=2026-07-09 全量摸排（24 仓 956 条 BR 逐条对撞源码）时各审计 agent 报告的 `missingRules`。
> **不是错误**：这些不是 BR 写错（写错的 13 处 deviation 已在同批次修正），而是**覆盖缺口**——多为边缘分支、运维端点、灰度过渡态、死代码残留，PRD 生成的核心路径用不到。
> **处置**：本次只登记不补。PM 后续若某条进入 PRD 视野，再经 `/sync-core` 从代码写入对应 BR。
> **优先级标注**：🔴 建议补（影响核心流程理解）｜🟡 按需补（边缘/特例分支）｜⚪ 可不补（死代码/运维/测试残留）

---

## finance 域

### jifen-soa
- 🟡 FinanceAccountMqListener：transactionCode 以 `_BACK` 结尾时改走 ROLLBACK 账务来源（回滚流水标记路由），BR-ACT-015 未采此分支
- 🟡 查询类接口（detailBeans/collectTransactionDetail/balanceBeans/queryTransaction）受 `activityStatusVerifyIsStop` 开关控制，关时校验活动状态=FINISHED 直接拒绝——查询路径的活动状态校验无 BR
- ⚪ JingBeanCommonRpcServiceImpl.setBusinessCategoryId：domain 处理（默认 jposadmin、isJsfDomainOpen 开关、domain>100 告警截断）无 BR
- 🟡 JD facade 另有 rollbackBeans(pin,sn) 入口，从 ducc rollbackBusinessConfig 构造回滚请求（MD5 签名），与 BR-ACT-017 任务式回滚是不同入口
- ⚪ FinanceDetailMessageJobImpl.getJob 用 id%5 分片路由，多实例任务分片机制未采

### marketingbeans
- 🔴 回滚优先级抢占：RollBackServiceImpl.marketingBeanConsumeRollBack 的 canPriorityProcess()——消费回滚时若原营销豆扣减异步任务未执行，发优先级 MQ + 3 分钟防重缓存让原扣减插队先跑，避免回滚扑空。BR-CSM-003 未采此时序机制
- 🟡 回滚参数补齐 DUCC 开关：RollBackServiceImpl.fillRequest() 对 getRollbackParamFillBusinessIds() 命中的 businessId，回滚时用原流水回填空入参（按 businessId 白名单）
- 🟡 余额重算第三变体：IncomeServiceImpl.compareMarketingBalanceByDetail() 把「有扣除流水即失败」前置闸注释掉，按去重明细重算回填（对账/修数用途），BR-INC-015 只记带前置闸的两个入口
- 🔴 退款(Refund)与退单(ChargeBack)是两套独立异步任务管线：SingleRefundTaskNewServiceImpl vs SingleChargeBackTaskNewServiceImpl，各有 sendRiskMonitor/风控 MQ/数据监控 worker。BR-CSM-014 记了 Refund 转移，但两条管线入口区分与各自 newTaskFlag 路由未拉齐

### pop-bean
- 🔴 BeanGatewayServiceImpl.createPlanMarketingPool 只对 COMMON(1)/DIRECT(3) 计划类型才真正建营销豆池，FEE/LOOP/TRANSFER 即使命中营销豆开关也静默不建池。BR-POP-013 漏此类型门限
- 🟡 sendBeanByPin 发放前先 getRealPin(pin) 把加密/别名 pin 解析成真实 pin，解析失败抛 BEAN_SEND_PIN。BR-005 未提入口的真实 pin 解析
- 🟡 BeanManagerImpl.transferBean（计划间中转发放）与 operationBeanPondStatus（豆池启停）无 BR——TRANSFER 计划的转移执行链路缺一条规则
- 🟡 chargeServiceFee 自提柜分支（businessId>0）用 redis key chargeFee+beanPlanId 做 exists 判重，与采销部门分支互斥；BR-007 提了 setnx 但未点明先 exists 再 setnx 两段式

### pop-bean-man
- 🟡 submitApp 新建备案默认预置一条 closePlan 接口权限（applicationPage 固定塞入）
- 🔴 补发用户京豆 BeanSendMqServiceImpl.retry 对副账户(sub)用硬编码 configInfo（callerId=145/businessId=3030/topBusinessId=10117/secondBusinessId=10122），主账户(main)才用 account.getConfigInfo()。BR-040 只说先副后主，未采副账户硬编码路由
- 🟡 incomeUserBean 请求构造：sn=sourceType+id、businessBill2=venderId_planType、pin 经 analyzePinToRealPin（逗号取首段）——幂等键与账单号构造细节未入 BR
- ⚪ copy 端点可克隆备案单（置空 id/accessId）复制新建

### jingbean-core
- 🔴 无感换货虚拟余额算法：dynamicCalcBeanBalance『用户余额=当前余额−冻结豆数+原单豆数』+ DUCC isLimitJingbeanRange 开时卡控新单用豆数≤原单（transformJingbeanAmount）防退豆失败。BR-DCAL 未收此业务开关
- 🟡 余额读取乐观/悲观策略：ConsumeBeansService.isPessimisticWithBalance 按 DUCC getIsBalanceFromCache + 订阅关系 pessimisticUserBalance==1 决定查缓存还是直连库
- 🟡 营销豆切量灰度开关：SwitchTool.isHitMarketingBeanSwitch(pin) 命中则回滚/退款任务置 newTaskFlag=1（新老营销豆链路切换）
- 🟡 退款超发校验 TODO：RefundServiceImpl.isRefundOversold 内注释『todo 是否普通豆、营销豆分开校验』——当前合并算 needReturnAmount，已知未拆分风险点

### bean-deduction-rule
- 🟡 deductionRuleSplit（独立京豆拆分入口）硬编码 getRule(site=0, channel=10000) 加载组套规则再调 OCS 拆分，BR-46/47 只覆盖 beanFeesSplit 费项分摊
- 🟡 checkUseRuleDetailIsNotExist：B商城非平台豆(group!=2)账户 useRuleDetail 为空触发 0009，BR-48 列了码但未单列触发逻辑
- ⚪ checkResultIsEqual：主站保留新旧代码结果比对影子日志（改造灰度遗留），非业务规则
- ⚪ idxGoods（指数商品属性标）常量已定义但未见引用

### jingbean-binlake
- 🔴 宿迁(sy)模块 JingbeanTradeRollbackMqMessageListener 有整套 resetPin/多积分类型(多租户)路由（isNeedResetPin/isProcessPointsType/pointsTypeSet），是主模块 BR-22~26 没有的 sy 专属能力，且区别于 sy 直播回滚 BR-40/41。完全未采
- 🟡 isNotUseCacheFlag 开关（是否完全不用 JimDB 缓存）配置表列了但无 BR 描述其 gate 路径
- ⚪ TransactionDetailBinlakeMqMessageListener 透传 topBusinessID/secondBusinessID 等十余字段给下游明细 MQ，BR-11 未记透传字段集合

### newadmin.jpos
- 🔴 createTargetActivity（定向活动创建）——第三条活动创建写路径，BR-044 只文档化 createOrderActivity/createInterfaceActivity 两路。responsibilities §26 明写「四类：订单/接口/定向/POP」，BR 只覆盖两类
- 🔴 updateIssueThresholdNumber——发豆阈值的另一条直写路径：仅更新活动+规则表+刷缓存、无状态校验、不走 OA，与 BR-049 的 updateIssue（需进行中/停止态+走 OA）是两个方法。同名概念存在「走OA」和「不走OA」两条写路
- 🟡 updateActivityApplicantAsync——改申请人时同步京豆财务 modifyBusinessAccounts（失败 setRollbackOnly 回滚）。BR-011 只覆盖改有效期的财务同步
- 🟡 getActivityIdByBusinessId——活动信息缓存受 DUCC isActivityCache 控制（影响读路径）

---

## budget 域

### jingbean_erp
- 🔴 ApprovalAction.add（web 审批申请路径）存在分摊比例求和校验：`departmentList==null || totalPercent==100` 才提交。与 BR-BGT-017 只覆盖 JSF createActivity 路径（无求和校验）形成对照——**存在第二条建池入口且带 100% 强校验**，读者若把 BGT-017「不做求和校验」当全局结论会误判
- 🟡 authoritySettingPrivacy 与 getAuthorityByKey 两个内部授权接口未入 BR（与对外 authoritySetting 是两套入口/文案）
- 🟡 modifyBusiness 支持修改 relationBeanPoolId（营销豆池关联普通豆池），BR-BGT-015 列了但未展开跨豆种语义

---

## jobs 域

### newsoa.jpos
- ⚪ FinanceDetailMessageJobImpl.getJob 的 id%5 分片方法在 singleHandle 未被调用（历史残留，当前不生效）
- ⚪ PushMessageJobImpl.balanceBean 在动账推送主链路未被调用（残留）
- 🟡 ruleFilter 的 FIXATION 生产用 getEndValue()（BR-JOB-11 采对），但测试方法 ruleFilterTest 用 getInitValue()——测试路径与生产口径不一致（潜在坑）

### jingbean.dataBack.worker
- ⚪ clean(重算水位)cron=午夜，主迁移 quartz00x.autoStartup 在 dev 全 false（真实调度在 cw-worker 中心化）
- ⚪ TransactionDetail_SqlMap.selectForList 非迁移主链查询，未入 BR
- ⚪ 死代码侧 DetailServiceImpl 等未被 BR-027 逐个点名（已泛化覆盖+标死代码）

### points-expire
- 🔴 UserAccountServiceImpl.queryForUserList 双分支路由：主站(JD_COM/JING_XI)走 queryForUserList（无过滤），其余积分类型走 queryForUserListByPointsType（带 site/tenant/pointsType 过滤）。BR-EXP-033 未区分（与已修正的 EXP-033 deviation 配套）
- 🟡 queryDetailList 内层 pageSize=10000 游标翻页循环查全量流水，BR-EXP-003/004 未提单库内万条分页
- 🟡 PointsExpireDelController.delUserYearBalanceBeansById（按 id+pin 单条删）未入 BR-EXP-043
- ⚪ deleteByYear limit 10000 + delUserYearBalanceBeansAll 用 200表×500次循环批删，清理批量规模未记

### jbeanAccount
- 🟡 calulateForOneDay：每月1号补跑上月跨月临界用户收支（day!=1直接return），BR-01~04 只覆盖常规累加
- 🟡 transferData/calulateByPinNoRepeat 的 REPEAT_NUM 机制：去重时统计重复金额落 result，BR-24 只提去重未提重复金额上报
- 🟡 多环境风控阈值差异：dev income=1/consume=-1，生产 income=20/consume=-100；BR-07 只标生产值
- 🟡 queryExpriePinDeduct 无过期豆分支：exprieValue<=0 落 status=NO_DEDUCTIONS(5)，与 BR-15(余额≤0) 是不同入口的相似落账

### jpos.work
- 🔴 TaskToolController(/taskTool/*) 提供全部定时任务手工触发 HTTP 运维接口（doActivityExpiredService/doAutoStopActivityService/doCompareBusinessBalance 等），是重要运维干预入口，BR 只采了 ToolController.switchWorker
- 🟡 ActivityMapper 并存两个临期查询：范围版 queryActivityExpiredDaysList（BR-46 已采）+ 旧版精确 queryActivityExpiredList（疑废弃），BR 未标废弃状态
- ⚪ ToolController 暴露 /tool/viewFile（回显数据源明文密码）与 /tool/setSplit（运行时改内存配置）等调试端点

### jingbean-data-work
- 🟡 商业化 binlog 源解析约 20 列但 buildUserStatisticsRequestDTO 只用 9 列，BR 未点明「解析≠使用」口径
- ⚪ JimdbKeyEn.INCOME_EXPEND_DAY/MONTH 两个 48h 键已定义但全仓无引用（未用键）
- 🟡 day 源顶层 onMessage 用 UMP profiler 包裹、任一异常 rethrow 触发整批重投，BR 只在各分支讲重投未提顶层兜底

---

## board 域

### jpos-board
- 🟡 UserJingBeanServiceImpl 是与 JingBeanBusinessServiceImpl 并列的第二条历史明细取数路径（高持豆用户 7 天流水页），BR-36 仅提签名一致，未覆盖其 queryPageByPin 逻辑
- 🟡 DeptServiceImpl.getDeptByErp/getDeptNameFromHr 调 HR 组织服务（MD5 签名，resStatus=200），BR 仅采了 pushUserDept
- ⚪ ActivityServiceImpl.queryPageByCondition 的 uvPercent 用整型除法（结果截断为0或1），潜在展示缺陷
- ⚪ EPlusLevel/EScoreLevel 枚举承载会员级别/京享值编码→中文翻译，未在 BR/DUCC 索引登记

### jpos-board-frontend
- 🟡 下载 URL 路由表（val=1→jingBeanBusiness/excel、val=4/5→各统计导出端点），BR 未采导出端点映射
- 🟡 queryHistoryData 硬编码 pageSize=30 + sort=date,asc 固定，BR-06 未提
- ⚪ 3 处「赋值当判断」JS bug（index.js:251 `if(index=2)` 恒真等），代码缺陷 BR 未记
- ⚪ scoreLevel 6 档价值分层业务释义，BR-23 只记数值区间未记语义

---

## sep 域

### jd-sep
- 🔴 SupplierHolder 的 @LafValue("sep.new.white.bisiGroupList") 白名单（控制哪些 businessGroup 走新版接口）——新旧路径切换的第二个开关维度（除 DUCC scoreNewSupplier 全局开关外的业务组灰度），BR 未采
- 🟡 京豆三条隔离豆池对应三个独立 JSF facade bean（七鲜 ztcs/青绿 points-qinglv-lf/发豆 xstore-history-data），BR-029 讲了新旧路径但未点明旧路径按业务线物理隔离
- 🟡 SupplierHolder.getSupplier 对 CRM_SHOP+chinaMobileBusinessType 硬路由到 chinaMobileSupplier（中移动店铺积分特例）

### jposMiddleware
- 🔴 queryExpirePointsList（近7天过期列表）有独立降级开关 marketingExpiresDetailIsStop + 多级 expireDayNum 解析（pointsType_buId_tenantId→...→默认7），BR-056 只覆盖 expireIsStop 年底预估，7天列表完全没采
- 🟡 RefundCodeEnum 还有 SUCCESS(1005)/EXCEPTION(1006)/ENFORCE_EXCEPTION(1007)，退款外层 catch 系统异常返回 1007，BR-015 未描述系统异常返回码
- 🟡 reverseBeansQueryForOrderId（按 orderId 无 skuId，返回 skuId→已发豆数 Map，按 businessBill2 聚合）是第二个逆向方法，BR-017 合并陈述未单列「按SKU聚合成Map」
- 🟡 JingBeanPoolJsfRPCImpl 还有 transfer/modifyBusinessAccounts/authUpdate/getKeyById/auth 等豆池管理操作，BR 仅采了 append(067)
- ⚪ DUCC 开关 pointsTypeFromEnumIsStop 存在但无 BR

### dispatchsvc
- 🔴 buildTransDetailBySendDetail mapper：b2b_rebate_detail_flow(发豆子流水源)→transactiondetail 固定 trans_type=INCOME_SUB_FLOW(2010)，是第5类 DB 写映射，BR-DSP-030/043 漏此发放明细同步
- 🔴 ConvertorConfig.OPERATE_ORIGIN_TRANS_CODE_CONVERTOR 的 origin_trans_code 派生规则（CANCEL_FREEZE/FREEZE_USE→'2005_purchaseId' 等），退款/回滚链路溯源原交易号关键映射，BR-DSP-027 只覆盖 operate 拦截器侧回查，未覆盖入库 convertor 侧拼接
- 🟡 byJcbOperateType 白名单收敛：只接受 operate_type∈{0,1,3,5,6}，遇 2/4/7 抛 ILLEGAL_ARGUMENT——入库 convertor 这层独立类型校验闸，BR 未点明
- 🟡 每行同步注入的魔法常量（DEFAULT_TENANT_ID=1024/DEFAULT_SITE=301/points_type=7 等硬编码写入积分中台每条记录），BR-DSP-044 只提 account_group 映射
- ⚪ ActivityStatus 枚举重名值：ONGOING(1)与ONGOING_OUTOFDATE(1)同值1，后者实际不可达（哑枚举潜在坑）

---

## shoppingbeans 域

### admin.shoppingbeans.jd.local
- 🔴 京享值服务号 301（getScore(pin,301)/getDays(pin,301) 的业务线枚举魔法参数），决定查哪条京享值口径，PM 侧若调此参影响京享值门槛与手动领取天数。BR 未显式收录
- 🟡 handleTaskV2 的「新旧 BU 返豆策略灰度比对」（isAllowOrderSendBean vs V2，dealMatchResult 只记差异不启用新策略）——正在灰度的过渡态开关面，BR-006 未提
- 🟡 产业带包邮/指数交易二段单场景（CompositeMainSkuFlag/IndexTransFlag→cartService→供货sku映射平台sku）商品映射旁路，BR 未采（影响返豆归属到平台sku）

---

## mall 域

### fin-point-mall
- 🔴 混合支付用户端取消资格链路 checkUserCanCancelMixPay：需同时满足商品类型可取消+积分已扣减/无需扣减+兑换单=待支付+支付单空或待支付+收银台 JdPayTradeStatus=CREATED。BR-49 只覆盖 isCheckWareAndExchangeStatus
- 🔴 用户取消权限矩阵 checkUserCanCancelAuth（伊藤组 GIFT/CUSTOM+自提可取消；COUPON 仅 PLUS 组且 SELF_MARKET；非伊藤组仅特定类型可 C 端取消，其余抛 CANT_CANCEL）
- 🟡 京豆余额查询路径 PointGatewayImpl.getUserPointBalance 经 balanceBeans 查余额（对应 POINT_CHECK 校验步），BR-08 只描述 deduct/rollback

### point-shop-sep
- 🟡 积分余额/明细查询（queryUserScore→balanceBeans、queryUserScoreDetail→detailBeans）非成功码抛 ERROR_PARAMETER，BR 只收了过期查询 BR-19
- 🟡 BR-16 增加类部分回滚遗漏失败分支：反向扣减前查余额若返回非成功码抛 ERROR_REQUEST_API，BR 只写余额>0/≤0 两分支
- 🟡 回滚请求 secondBusinessId 覆盖逻辑（rollbackSecondBusinessId 非空时替换），回滚专用路由细节未采
- ⚪ UserScoreProviderServiceImpl.queryStatScoreDataBeforeEventDate（集团维度积分汇总+持有人数）responsibilities 有列但无 BR
- ⚪ 逐租户 UMP 监控埋点（运维可观测性）

### point-shop-sep-score
- 🟡 白名单用户完整审批链路（RiskUserWhiteAdd/Approve/Invalid/Query），BR 只覆盖黑名单侧（BR-29/31）
- 🟡 积分联合能力（ScoreUnionAddApply/QueryDetail/QueryList）多业务方积分互通申请流程完全未采
- 🟡 ScoreIncomeOperateNoBusiHandler（无业务身份的发放变体，与主 Handler 并列）未采
- 🟡 手动发放/手动扣减（DELIVER_MANUAL=5/CONSUME_MANUAL=6）运营后台入口 Handler 未单列
- ⚪ 批量/删除类写操作 ScoreChangeBatchAddHandler、ScoreChangeAndUserDataDelHandler 未采

---

## 汇总

| 优先级 | 数量（约） | 建议 |
|--------|:---:|------|
| 🔴 建议补 | ~15 | 影响核心流程理解，PM 若做相关 PRD 优先经 /sync-core 补 |
| 🟡 按需补 | ~35 | 边缘/特例分支，进入 PRD 视野时再补 |
| ⚪ 可不补 | ~20 | 死代码/运维端点/测试残留，一般不必补 |

> 下一步：本台账不阻塞任何工作。PM 做某应用 PRD 时，可先查本台账对应段，判断 🔴 项是否需先 /sync-core 补齐再进入 draft。
