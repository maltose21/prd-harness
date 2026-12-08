# 京豆财经域术语表

> 基于京豆部门 24 个代码库分析提取（核心 4 仓 jifen-soa/marketingbeans/pop-bean/pop-bean-man + 用户交易/抵扣/回源/运营/预算/任务/看板/商业化/购物返豆/积分商城等，全量见 asset-index.yaml）。消除需求文档中的歧义。
> 本表为 domains/finance 领域字典：保留京豆术语 + 代码层开关/字段名（如 chargeBackDowngradeSwitch、sendpay、buid），作为内部验证与消歧依据。

| 业务术语 | 业务定义 | 易混淆点 |
|----------|---------|----------|
| 京豆 | [AI提取] 京东积分，默认约 100京豆≈1元人民币（实际兑换比率按站点 Sites.兑换比率 可配置，非硬编码常量） | 系统内部代码称 jf/jpos |
| 积分(Jf/jpos) | [AI提取] 京豆在系统中的内部称呼 | jf = 积分 = 京豆，同一概念 |
| 营销京豆(MarketingBeans) | [AI提取] 有自定义有效期的京豆（2026后新发唯一类型） | 台账在 marketingbeans（与普通豆同库），有效期=发放日+配置天数、按到期日分桶 |
| POP京豆 | [AI提取] POP商家自费购买并发放给用户的京豆 | 商家付费，京东出豆 |
| 京豆收入(Income) | [AI提取] 京豆进入用户账户的动作 | 对应 IncomeJfDomainService |
| 京豆消费(Consume) | [AI提取] 京豆用于抵扣订单 | 有普通消费和强制消费两种 |
| 强制消费(EnforceConsume) | [AI提取] 系统强制扣减京豆（如违规回收） | 区别于用户主动使用京豆 |
| 京豆回滚(Rollback) | [AI提取] 退单后京豆退还 | 对应 RollbackJfDomainService |
| 京豆过期(Expire) | [AI提取] 超过有效期的京豆自动失效 | 对应 ExpireJfDomainService |
| 积分池操作(OpsJfPool) | [AI提取] 对积分池的管理操作 | — |
| 商家账户(BeanAccount) | [AI提取] POP商家的京豆储值账户 | 有充值(charge)和扣减，有状态(BeanAccStatus) |
| 账户充值类型(BeanAccChargeType) | [AI提取] 商家账户的充值方式分类 | — |
| 发放计划(BeanPlan) | [AI提取] 商家预设的定时/条件触发发放规则 | 有类型(BeanPlanType)和状态(BeanPlanStatus) |
| 发放计划状态(BeanPlanStatus) | [AI提取] 计划的生命周期状态 | — |
| 发放计划风控等级(BeanPlanRiskLevel) | [AI提取] 根据发放规模确定的审核级别 | — |
| 回收计划(BeanRecoverPlan) | [AI提取] 异常发放的京豆回收机制 | — |
| 发放方式(BeanSendMode) | [AI提取] 实时发放/异步发放 | — |
| 发放用途(BeanSendPurposeType) | [AI提取] 标识京豆用于什么场景 | — |
| 发放结果(SendResultType) | [AI提取] 发放操作的结果状态 | — |
| 回收结果(RecoverResultType) | [AI提取] 回收操作的结果状态 | — |
| 京豆流水(BeanAccountFlowRecord) | [AI提取] 商家账户的收支流水记录 | — |
| 发放日志(BeanLog) | [AI提取] 京豆发放的操作日志 | 有类型(BeanLogType)和状态(BeanLogStatus) |
| 服务费(ServiceFee) | [AI提取] 商家使用京豆发放服务的费用 | — |
| 京豆文案(Copywriter) | [AI提取] 京豆相关的展示文案管理 | jifen-soa 中 BeanCopywriterService |
| 积分兑换(Exchange) | [AI提取] 京豆兑换商品/权益 | jifen-soa 中 ExchangeJpeasService |
| 用户属性(UserAttribute) | [AI提取] 影响京豆策略的用户标签 | jifen-soa 中 UserAttributeService |
| 接口监控(InterfaceMonitor) | [AI提取] 京豆接口调用的监控统计 | — |
| 接口白名单(InterfaceWhite) | [AI提取] 京豆接口的调用方白名单 | — |
| pin | [AI提取] 用户唯一标识（京东账号） | — |
| venderId | [AI提取] 商家唯一标识 | — |
| JSF | [AI提取] 京东内部 RPC 框架 | 类似 Dubbo |
| JIMDB | [AI提取] 京东内部 Redis 缓存服务 | — |
| 回滚(Rollback) | 提单卡单时撤销消费操作：**原批次未过期则恢复原批次余额并加回分桶；原批次已过期则不退回、改记过期明细，用户拿不回该部分**。以新增 ROLLBACK 流水实现 | 区别于 reverseChargeback，回滚是"撤销/还原"（非无条件）[PM口述 2026-06-05 + 代码验证 BR-CSM-003] |
| 逆向退豆(reverseChargeback) | 退款退货时重新发放京豆（不是退回原账户，是新发一笔） | 区别于回滚：逆向是"补偿发放"。**2026-01-01 改造：旧规则=重算有效期、新发 90 天营销豆；新规则=按原营销豆批次原有效期不重算（已过期不退）**；降级开关开/找不到原流水时发 180 天 [PM口述 2026-06-05 + 代码验证 SingleRefundTaskNewServiceImpl:592/634] |
| 普通豆 | 发放时不配自定义有效期、但被设定 end_time=发放次年底（getNextYear）的京豆；2026-01-01 前发放的存量 | **不是"无有效期"**——次年12-31过期，过期走年度FIFO聚合。已停发，只有存量在消耗 [PM口述 2026-06-05 + 代码验证 BR-BAL-012] |
| 营销豆 | 有自定义有效期的京豆（发放日+豆池配置天数），2026-01-01 后所有新发放都是营销豆 | 不同批次有效期可能不同，按到期日分桶(calcYearIndex) [来源:PM口述 2026-06-05] |
| SN | 接口幂等序列号，由调用方生成的必传字段 | 不传则接口拒绝 [来源:PM口述 2026-06-05] |
| 聚宝盆 | 京东退款系统，逆向退豆的唯一调用方 | 从台账获取应退金额后调 reverseChargeback [来源:PM口述 2026-06-05] |
| 结算中台 | 京豆消费的调用方，卡单时负责调回滚接口 | [来源:PM口述 2026-06-05] |
| chargeBackStatus | 营销豆消费明细的退回状态字段：0=未退，1=部分退回，2=全部退回。退豆时遍历跳过 status=2 的，更新用乐观锁 | [代码验证] |
| dayData | 退豆计算阶段的产出，TreeMap<日期字符串, 金额>，按到期日聚合的退回金额。发放阶段按此逐日期新发营销豆 | [代码验证] |
| chargeBackTask | 异步退豆任务表。关键字段：reqAmount(请求退还总额)、chargeAmount(累计已退金额)、expiredAmount(累计过期金额)、dayCnt(日维度条数)、dayData(日维度聚合数据)、status(INIT/SUCCESS) | [代码验证] |
| newTaskFlag | 异步退豆新旧版路由标识。"1"=走新版(SingleChargeBackTaskNewServiceImpl)，否则走旧版 | [代码验证] |
| chargeBackDowngradeSwitch | 退豆降级开关。开启时：**新版异步路径**跳过批次计算直接发一笔 180 天营销豆；**同步路径/旧版异步路径**按条数或金额阈值发普通豆或营销豆（无固定 180 天） | [代码验证] |
| chargeBackBeanAmountThreshold | 退豆最小营销豆发放量阈值。请求金额低于此值时改发普通豆 | [代码验证] |
| marketingChargeBackSwitch | 营销豆退豆**新旧实现开关**：开=同步退豆走新版台账记账路径(chargeBackIncome)，关=走旧版退豆逻辑(chargeBack)。两条路径内部都按阈值(isLimitThreshold/chargeBackBeanAmountThreshold)决定发营销豆还是普通豆——豆种选择与本开关无关（旧版正常也发营销豆） | [代码验证] |
| Refund（退并转） | 退款+转移复合场景（无感换货）。携带 transferAmount 和 transferOrderNo，将部分退豆金额转移到新订单 | [代码验证] |
| calcYearIndex | 营销豆余额分桶算法：桶号 = 过期年份 % 5。UserAccounts 表的 marketingBalance0-4 五个字段按此分桶 | [代码验证] |
| 积分池(JfPool) | 京豆发放的预算管理单元，活动发放从关联豆池扣减额度。有豆池超发校验（缓存原子扣减） | [代码验证] |
| 活动规则(ActivityRule) | 每个 businessId 对应的配置集：活动状态、有效期、发豆阈值、风控等级、站点、营销豆标识、关联豆池 | [代码验证] |
| sendpay | 支付/下单渠道编码字段，按固定"位:值"识别渠道（如第693位=1 表示健康BBC）。返豆屏蔽的多维识别维度之一 | 与 buid 同为渠道/站点识别维度，常做黑白名单 [来源:#13/#14/#19 返豆屏蔽实证] |
| buid | 业务站点 ID（如 301=主站、385=某子站点）。返豆屏蔽/准入按站点白名单判定 | 与 sendpay 同为渠道/站点识别维度 [来源:#13/#14 返豆屏蔽实证] |

<!-- 新增术语追加在表格末尾 -->
