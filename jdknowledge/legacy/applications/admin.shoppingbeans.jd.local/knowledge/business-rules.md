# admin.shoppingbeans.jd.local 业务规则（权威正文）

> 本文件为本应用 BR 权威副本（代码真相层）。domains/finance 注册表只保留索引指向此处。
> 来源：源码逐方法验证（~/jd-repos/admin.shoppingbeans.jd.local）+ codegraph 锚点确认。原始候选来自 docs/training/arch-analysis/19-admin_shoppingbeans_jd_local.md（SB-BR-01~40），本轮已对全部规则重新对照源码。
> BR ID 用本应用专属前缀 **BR-SHOP-**。
> **锚点列只写 ClassName.method（不写行号，行号随代码漂移）**；锚点已用 codegraph/grep 确认存在。技术名仅供内部验证，PRD 输出用业务语言。

## 归属与边界说明

- 本仓是购物返豆的**计算与发放编排方**，BR 全部归本仓。
- 涉及"京豆账户余额/有效期/过期"的规则**不在此**（归京豆运营平台 JPos / jifen-soa / marketingbeans）。本仓 BR 只到"产生发放指令 + 维护自身台账 + 对账通知"为止。
- **关键不对称（本轮核实）**：正向发放本仓直接调京豆运营平台发放接口（incomeBeans）；**大盘逆向退款本仓不直接调京豆扣减接口**（接口已注释停用），只写自身 DEDUCT 台账并对 POP 商品发对账 MQ，实际账户扣减/结算由下游完成（见 BR-SHOP-045）。多积分类型（茅台/酒水等）逆向则**直接调强扣接口**（见 BR-SHOP-046）。
- 青绿/茅台/酒水/减碳值/PLUS/黔货出山等多积分类型的发放/强扣指令在本仓（BR-SHOP-037/038/046），但其各自的账户记账归对应积分域。

---

## 大盘返豆计算（calc）— 订单完成→校验→比率→基础豆→上限→监控→重试

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-001 | 订单机构号 orgId 为 0 时不予发豆，开关 isignoreOrgIdZero 开启时直接抛异常丢弃该消息（新版 V2 与旧版 listener 同逻辑，旧版已 Deprecated） | OrderCompleteV2MqListenerImpl.buildOrderMqEntity；OrderFinishMqListenerImpl.buildOrderMqEntity | 高 |
| BR-SHOP-002 | 订单完成消息去重：HBase 与 ACF 双写防重表、读时先查 ACF 再查 HBase（任一命中即视为重复丢弃）；当 ReadAcf 与 ReadHbase 两个读开关同时关闭则抛异常（防止防重失效，靠发放幂等兜底） | OrderMqWorkServiceImpl.isNoRepeat / insertRepeatToHbase / insertRepeatToAcf | 高 |
| BR-SHOP-003 | 计算按 PIN 维度加 JIMDB 分布式锁（锁键 PIN_HANDLER_LOCK+pin）串行处理，避免同一用户多订单并发；拿不到锁则还原任务状态延后处理（错误码 PIN_LOCK），不结束本次 job | OrderTaskWorkServiceImpl.handleTaskV2 | 高 |
| BR-SHOP-004 | 订单维度发豆校验链（大盘=公共校验+发票类型）：订单类型 + 支付渠道(sendPay) + 发货信息，三项构成公共校验；大盘额外叠加发票类型校验；**多倍返场景只走公共校验、不校验发票类型**。BU 校验额外叠加（见 006） | OrderTaskWorkServiceImpl.handleTaskV2（checkOrderType / checkOrderSendPay / checkOrdeShipmentInfo / checkOrderInvoiceType） | 高 |
| BR-SHOP-005 | 秒送/线下门店自提订单（配送方式 SHIPMENT_TYPE_76=76 且 门店自提小类型 STORE_PICK_SHIPMENT_TYPE_5=5，两条件同时满足）不发豆 | OrderTaskWorkServiceImpl.checkOrdeShipmentInfo | 高 |
| BR-SHOP-006 | 大盘返豆按 BU 白名单控制（开关 getSendJingBeanBuWhiteList，逗号分隔）：仅白名单内 BU 发豆；**白名单为空字符串时一律不发**；订单无站点信息时按 bu=-1 处理（必不命中白名单→不发并落库 -1） | OrderTaskWorkServiceImpl.checkBu / checkBuWhite | 高 |
| BR-SHOP-007 | 商品维度发豆校验，两条任一不通过则该 SKU 不返豆：①命中黑名单（SKU 维度 或 店铺维度）；②用户京享值校验——**仅当京享值开关 getUserTotalScoreSwitch()==1 时生效**，京享值 **≤ 配置阈值 getUserTotalScore()（默认 200，非硬编码）** 则跳过该 SKU 并记原因日志。阈值与开关均可配 | OrderTaskWorkServiceImpl.handleTaskV2（checkBlackList）/ checkUserTotalScore | 高 |
| BR-SHOP-008 | 基础豆计算公式：返豆数 = 优惠后 SKU 金额 × 送豆比例（比例先 setScale(4, HALF_DOWN)）× 100（京豆与人民币换算 1 元=100 豆），最终 setScale(0, ROUND_DOWN) 向下取整 | SkuPointsCalcAbilityExtImpl.calc | 高 |
| BR-SHOP-009 | 返豆门槛：比率/优惠后金额/设置金额任一 ≤ 0 直接不返；优惠后 SKU 金额 < 设置金额 × SKU 数量 时不返豆（记原因日志 SKU_AMOUNT_LESS_BASE_AMOUNT） | SkuPointsCalcAbilityExtImpl.calc | 高 |
| BR-SHOP-010 | 单个 SKU 最大返豆上限 = SkuMaxBeans.MAX(1000) × SKU 数量；计算额外豆（ratioType=ADDI 且已有基础豆>0）时上限扣减已发基础豆；返豆数超上限则按上限发 | SkuPointsCalcAbilityExtImpl.calc；SkuMaxBeans（MAX=1000） | 高 |
| BR-SHOP-011 | 默认兜底比率千分之一(RATIO=0.001)、默认门槛金额 50 元(AMOUNT=50)，无一级或二级类目时直接用兜底。**万分之五(RATIO_NEW=0.0005) 仅在 POP 分支内生效**：当 POP 商品一级类目为电脑办公(670)/家用电器(737)/手机(9987)/数码(652) 之一时，兜底比率改为万分之五——**自营分支不应用此覆盖**（自营未配置时仍用千一/50） | SkuRatioCalcAbilityExtImpl.calcRatioAmount；DefaultRatioAmount(RATIO/AMOUNT/RATIO_NEW)；ProductFirstCategory(PC=670/HOME=737/PHONE=9987/DIGIT=652) | 高 |
| BR-SHOP-012a | 自营/POP 唯一识别依据：调用外部 GMS 的 `goodsTypeDiscerner.discern(skuId)`，返回值 (>0 且 <10，即 1~9) 或 ==20 判为 POP_SKU(2)，其余判为 SELF_SKU(1)；自营/POP 是商品维度属性，不由比率/出资方反推。下游发豆比率(012/013)与退款扣豆(022)均以此 skuDataType 分流 | SkuDataTypeCheckAbilityExtImpl.check（goodsTypeDiscerner=com.jd.gms.GoodsTypeDiscerner）；SkuDataType(SELF=1/POP=2) | 高 |
| BR-SHOP-012 | POP 商品比率规则：先查自营比率，**若自营比率为 0 则 POP 直接返 0**（记原因 POPRAION_EQ_SELFRATIO_IS_ZERO）；POP 配置比率 > 兜底比率时才用配置比率，其差额(popRatio-兜底)计入额外豆，否则用兜底 | SkuRatioCalcAbilityExtImpl.calcRatioAmount | 高 |
| BR-SHOP-013 | 自营商品比率：取自营类目配置比率与门槛金额（比率与金额均非空才取），未配置则用兜底（千一/50 元） | SkuRatioCalcAbilityExtImpl.calcRatioAmount | 高 |
| BR-SHOP-014 | SKU 缺一级或二级类目时按兜底比率/金额返豆（千一/50）；skuDataType 既非自营也非 POP 时返 0 | SkuRatioCalcAbilityExtImpl.calcRatioAmount | 高 |
| BR-SHOP-017 | 返豆价值监控：大盘返豆豆值占实付金额比例超阈值（getSendJingbeansMoneyWarnRatio，默认 3，判式 sumNum×10000 > 实付金额分×ratio）触发 UMP 报警；虽 `throw RuntimeException` 但被同方法 `catch(Exception)` 吞掉——**仅报警不中断本单**，后续计算与发放照常进行；**多倍返豆(MULTIPLE_REBATE)不计入分子 sumNum**；风控监控 MQ 另有独立开关 getSendRiskMonitorMqSwitch，关闭则不发 | OrderTaskWorkServiceImpl.checkJpeansMoney / sendRiskMonitor | 高 |
| BR-SHOP-036 | 计算任务失败重试：重试次数 ≥ getWorkRetryTimesConfig().getCalcWorkRetryTimes() 置"不处理"(-1, NOT_PROCESSED)；否则按指数退避 baseDelay×2^retryTime（封顶 maxDelay，指数>16 直接取 maxDelay）延迟重试，并把错误码累加进 remark | OrderTaskWorkServiceImpl.restoreStatusAndIncrtimes；DelayTimeCalcUtil.calc | 高 |

---

## 京豆发放/派发（send）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-015 | 发放幂等：发放请求以 SN = 订单号_SKU_豆类型（businessId_skuId_jbeansType 拼接）为幂等键，京豆运营平台按 SN 防重；返回 0000(CODE_SUCCESS) 成功、0004(REPET_CODE) 重复**均视为成功**(return true) | JposServiceImpl.awardJpeas（CODE_SUCCESS="0000"/REPET_CODE="0004"） | 高 |
| BR-SHOP-016 | 发放金额为 0 时直接返回成功(true)，不调用发放接口；另有总停发开关 isCloseJposService（开则返 true 不发）与发放总开关 getWorkIncomeBeansSwitch（关则返 false 暂停） | JposServiceImpl.awardJpeas | 高 |
| BR-SHOP-042 | 派发处理：先取限流令牌→调发放接口；成功则写台账任务表(saveAccountTaskData)再删待发放任务；失败按即时还原开关 getWorkShoppingSendAtOnceReState 决定立即还原状态(否则等守护 work)；异常一律还原 | OrderJpeasTaskWorkServiceImpl.handleTask | 高 |
| BR-SHOP-044 | 计算/派发/写账各 work 均有动态限流令牌（DynamicRateLimiter 按 ERateLimiterKey 申请：CALC_WORK / SEND_JPEAS_WORK / SAVE_ACF_WORK / SEND_MQ_WORK），与总开关、抽数锁叠加做流量控制 | OrderJpeasTaskWorkServiceImpl.handleTask；OrderTaskWorkServiceImpl.extractData；ERateLimiterKey | 高 |
| BR-SHOP-047 | 商品赠豆（GiveList）独立发放：用独立豆池配置 givelistJingbeanConfigMap，**SN = 订单号_商品号(orderId_productId)，与大盘 SN 组成规则不同**；金额 0 跳过；0000 成功、0004 命中幂等均视为成功 | JposServiceImpl.giveListAwardJpeas | 高 |
| BR-SHOP-048 | 发豆台账按豆类型记账分项：额外豆(ADDI) 记入 addiNum、其余豆类型记入 baseNum；平台承担额外另记 extNum；台账 HBase 与 ACF 双写 | OrderAccountTaskWorkServiceImpl.handleTask（saveAccount4Hbase/4Acf） | 高 |

---

## 售后退款逆向扣豆（refund）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-018 | 订单完成前已发生售后退款的商品，从返豆任务中按退货件数均摊剔除（除不尽向下取整）；触发条件：开关 isCheckOrderRefundSwitch 开启 + 订单 sendPay 1023=1（存在售后服务单）+ 退款来源在白名单(getRefundFromSource) + 退款状态 refundStatus==13 | OrderTaskWorkServiceImpl.checkOrderRefund / checkRefundFromSource | 高 |
| BR-SHOP-019 | 退款逆向扣豆公式：实际扣豆数 = 发放豆数 × 退货件数 / 发放件数（totalNum × refundSkuNum / skuNum，**除法放最后做整数运算**避免精度丢失） | RefundTaskWorkServiceImpl.buildRefundJpeasTask | 高 |
| BR-SHOP-020 | 提前退场景丢弃：订单完成时间为空，或退款完成时间早于订单完成时间(refundTime.before(completeTime))，直接丢弃不扣豆 | RefundTaskWorkServiceImpl.handleTask | 高 |
| BR-SHOP-021 | 退款扣豆按豆类型聚合拆分承担方：商家承担取 MERCHANTS_CALC_TYPE={大盘基础BASE/合并MERGE/大盘额外ADDI} 的 JbeanNum 之和；平台承担取 PLATFORM_CALC_TYPE={BASE/MERGE/PLUS} 的 extNum 之和；多倍返(MULTIPLE_REBATE) 单独聚合并单独建扣豆任务。**平台承担部分仅当 SKU 为 POP 时发财智对账 MQ**（开关 isSendFinancialMqSwitch）；大盘退款无特定送豆类型时扣豆任务豆类型写为 NON_SPECIFIC | RefundTaskWorkServiceImpl.createRefundJpeasTask / sendFinancialMessage | 高 |
| BR-SHOP-022 | 自营 SKU 退款直接跳过扣豆（dataType==SELF 时 continue，自营返豆成本不逆向） | RefundTaskWorkServiceImpl.handleTask | 高 |
| BR-SHOP-023 | 重复扣豆订单屏蔽：JIMDB 存在人工标记键 RETURN__REPEAT_ORDER_ID_<订单号> 且值等于该订单号时，置"聚宝盆已处理"状态(CORNUCOPIA_REPETITION=99) 不扣 | RefundTaskWorkServiceImpl.handleTask（EMqStatus.CORNUCOPIA_REPETITION=99） | 高 |
| BR-SHOP-024 | 逆向任务异常处理：任务创建时间距今超过 2 小时(ChronoUnit.HOURS)仍失败则置无效(-1)不再重试；否则按还原开关 getWorkRefundAtOnceReState 还原为待处理(否则等守护 work) | RefundTaskWorkServiceImpl.handleTask / restoreStatus | 高 |
| BR-SHOP-045 | **大盘退款不直接调京豆运营平台扣减接口**（deductJpeas/popdDeductJpeas 接口已注释停用，本仓退款侧不引用 jposService）；退款扣豆 work 仅：①写 DEDUCT 类型台账（HBase+ACF，开关 getWorkRefundAccountWriteAcf/Hbase 同关则抛异常）②对 POP 商品发 POP 京豆对账 MQ(sendDeductMqMessage)。实际账户扣减/结算由下游（POP/京豆平台）完成 | RefundJpeasTaskWorkServiceImpl.handleTask；RefundAccountTaskWorkServiceImpl.handleTask / saveDeductAccount / sendDeductMqMessage | 高 |

---

## 京豆多倍返（rebate）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-025 | 多倍返独立发放：命中多倍返活动用独立豆池(rebateJingBeanConfigMap)发放，与大盘返分离标记计费类型(EJbeansType.MULTIPLE_REBATE=18)；计算受降级开关 isRebatePointsCalcSwitch 控制 | OrderTaskWorkServiceImpl.calcRebatePoints；JposServiceImpl.awardJpeas | 中（独立发放路径已读，活动命中编排侧依据片段） |
| BR-SHOP-026 | 多倍返活动两类来源：采销活动(PS)算平台部分、商家活动(MERCHANT)算商家部分；规则类型三种=倍率(MAGNIFICATION)/数量(AMOUNT)/金额比例(RATIO)；倍率档单件返豆上限随倍率等比放大(基于单件 1000 上限) | RebateActivityTypeEnum(PS/MERCHANT)；RebateTypeEnum(MAGNIFICATION/AMOUNT/RATIO) | 高（枚举与语义已核实；活动管理后台侧未逐行精读） |

---

## 黑名单屏蔽（blacklist）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-027 | 黑名单两级缓存：本地 Caffeine（maximumSize=100000，写后 30 分钟过期 expireAfterWrite）+ JIMDB；定时任务 0 秒首跑、之后每 5 分钟刷新本地缓存；大数据开关开启时按 id%1000 分 1000 页(ALL_BLACKLIST_PAGE_KEY_INDEX) | BlackListSoaServiceImpl.checkBlackList / cacheInfoToLocal | 高 |
| BR-SHOP-028 | 黑名单校验独立降级开关：预返(getPredictBlackListCheckSwitch)与实返(getActualBlackListCheckSwitch)分别可降级，降级时返回校验通过(放行=返豆)；实返校验异常会抛出，预返异常吞掉返通过 | BlackListSoaServiceImpl.predictCheckBlackList / actualCheckBlackList | 高 |

---

## 手动领取 / PLUS 分支（collect）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-029 | PLUS 会员标识：用户标识 userMark 长度>19 时取第 16~19 位(substring(16,19))；手动领取切量分支按 "201"/"101" 判 PLUS，流水合并扩展点仅按 "201" 判；PLUS 走流水合并扩展点(自动到账)，非 PLUS 走手动领取分支 | OrderTaskWorkServiceImpl.handleTaskV2；SkuPointsMergeAbilityExtImpl.merge | 高 |
| BR-SHOP-030 | 手动领取有效期天数按用户京享值动态获取（调京享值服务 getDays(pin,301)）；接口失败/数据为空则抛异常走重试 | OrderTaskWorkServiceImpl.handleTaskV2（joyvScoreService.getDays） | 高 |
| BR-SHOP-031 | 退款同步更新手动领取台账：按 base/addi 顺序均摊扣减待领豆；状态为已过期(EXPIRED)或待领取但已过领取截止时间(collectDeadline)的，写 HBase 过期账处理；**状态为已领取(COLLECTED)直接抛异常（不可逆）** | RefundTaskWorkServiceImpl.updateManualCollect（EManualCollectStatus.COLLECTED/EXPIRED/WAIT_COLLECT） | 高 |
| BR-SHOP-032 | 手动领取逆向幂等与并发：以退货 backId 做幂等键、订单号做 JIMDB 并发锁；获取锁失败抛异常("逆向手动领取获取锁失败") | RefundTaskWorkServiceImpl.updateManualCollect | 高 |
| BR-SHOP-049 | 待领取自动领取：定时任务有令牌闸门——配置 autoCollectToken 须等于当日 hash(Math.abs(date.hashCode())) 才执行（不匹配则跳过），再扫描未过期未领取台账逐条调领取(LING 渠道)；单条异常仅记录不中断后续 | ManualNotCollectAutoCollectTaskServiceImpl.execute / handleTableTask | 高 |
| BR-SHOP-050 | 待领取过期处理：定时任务扫描已过领取截止时间仍未领取的台账，逐条调自营服务转过期账(handleExpiredOrderTask)；单条异常仅记录不中断 | ManualNotCollectExpiredTaskServiceImpl.handleTableTask | 高 |

---

## 成本核算台账（ledger）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-033 | 台账 ACF+HBase 双读：优先读 ACF，结果为空或条数不全(size≠请求数)时用 HBase 兜底补齐缺失订单；两个读开关(ReadAcf/ReadHbase)全关时仅打 warn 告警(不抛异常) | ShoppingJpeasAccountGeneralServiceImpl.getOrderListSendAccount | 高 |

---

## 购物车/商详预返查询（predict）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-034 | 预返接口降级：开关 getOrderPredictBeansApiSwitch==0 时返回成功但豆数为 0（code "1111"）；单 SKU 优惠后价 ≤ 0 不返豆；本地结果缓存 Caffeine(maximumSize=100000) | ShoppingBeansManualCollectServiceImpl.getPredictBeans | 高 |

---

## 普票改增票重算（invoice，跨发票域联动）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-035 | 普改增重算：按发豆豆池 ID（incomeBusinessId 默认 75853）过滤购物返利发豆流水（全量拉流水后按豆池 ID 本地过滤）；过滤扣豆流水两套口径——仅查购物返利扣豆时用单豆池 CONSUME_BUSINESS_ID(默认 1453652)，普改增同时存在购物返利扣豆与普改增扣豆时用双豆池 CONSUME_BUSINESS_IDS(默认 "193,1453652"，193=普改增扣豆池/1453652=购物返利扣豆池)。按 SKU 聚合重算后调 rollbackeBeans 调整已发京豆 | JposServiceImpl.queryShoppingIncomeBeans / queryShoppingConsumeBeans / rollbackeBeans（INCOME_BUSINESS_ID_STR=75853 / CONSUME_BUSINESS_ID=1453652 / CONSUME_BUSINESS_IDS="193,1453652"） | 中（豆池 ID 为默认配置值，重算聚合主流程已读） |

---

## 多积分类型发放/逆向（multipoint，京豆外积分，账户记账归各积分域）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-037 | 减碳值强扣豆池非固定：按 businessId 实时查活动规则服务(activityRuleJsfFacade.queryActivityRule)取豆池配置(callerId/key/topBusinessId/secondBusinessId)，查询失败或任一关键配置为空则返回 null→强扣失败 | JposServiceImpl.carbonReductionEnforceConsumeBeans / queryCarbonReductionJingBeanConfig | 高 |
| BR-SHOP-038 | 多积分类型独立豆池：青绿/茅台/酒水/PLUS积分/黔货出山各自独立发放豆池与强扣豆池配置，且各自独立的发放成功/失败模拟开关 | JposServiceImpl.maoTaiAwardJpeas / wineAwardJpeas / plusScoreAwardJpeas / qianHuoChuShanScoreAwardJpeas 等 | 高 |
| BR-SHOP-046 | **多积分类型逆向直接调强扣**：茅台/酒水/PLUS/黔货等退款时调强扣接口 enforceConsumeBeans（**强扣，可扣成负数**），与大盘退款只记账(BR-045)不同；强扣失败抛 BusinessException；逆向任务创建超 **4 小时** 仍失败置 -1（不同于大盘 2 小时） | RefundGreenTaskWorkServiceImpl.handleTask；JposServiceImpl.maoTaiEnforceConsumeBeans / wineEnforceConsumeBeans | 高 |

---

## 送积分规则配置与命中检测（award-config，多积分类型适用）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-041 | 送积分规则配置(AwardConfig)由本仓持有并命中检测：维度共 7 类（SKU 白/黑名单、采销岗白名单、sendPay 白/黑名单、订单类型白/黑名单，ESendScoreConfigType），按积分类型 giveType 组织；**同一 giveType 可有多种黑名单但只能有一种白名单**；命中判定顺序=先校验所有黑名单（命中黑名单即按其结果返回）→再校验白名单→兜底：配了白名单但全未命中=不返积分，只配黑名单且未命中=返积分。配置增删走本仓持久化(saveOrUpdate/deleteByIds)，变更经 MQ 同步刷新缓存 | AwardConfigServiceImpl.hitAwardConfig / saveOrUpdate / deleteByIds / checkConfigType；ESendScoreConfigType | 高 |

---

## 自营/POP 比率 OA 审批（ratio）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-039 | 自营/POP 比率变更走审批流：新增/变更比率初始置"审批中"(PROCESSING=0)，审批通过(APPROVED=1)才生效，驳回(REJECT=-1)；状态机=审批中(0)/已审批(1)/驳回(-1)。**注：对接 OA 系统的调用在源码中为 TODO（"//TODO 接OA系统之后打开"），即 OA 推送当前未启用，仅落审批中初态** | SelfRatioAdminServiceImpl.editSelfRatio / querySelfRatioProcessingCount；ESelfRatioAuditStatus(PROCESSING=0/APPROVED=1/REJECT=-1) | 中（状态机已核实；OA 实际推送未启用） |

---

## 计算/派发总开关、抽数限流与状态守护（switch & daemon）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|--------------------------|--------|
| BR-SHOP-040 | 计算与派发均有 DUCC 总开关(getWorkShoppingCalcSwitch/getWorkShoppingSendSwitch 等)与抽数限流锁，开关关闭则跳过；抽数用 JIMDB 分布式锁（lockVal=本机IP_分片ID_时间戳）防多机重复抽取，锁有过期时间(getWorkShoppingExtractLockExpire)，释放前校验 lockVal 防误删 | OrderTaskWorkServiceImpl.extractData；OrderJpeasTaskWorkServiceImpl（getWorkShoppingSendSwitch） | 高 |
| BR-SHOP-043 | 状态守护 work：周期扫描卡在"处理中"(PROCESSING=2) 且最后修改超过间隔阈值(getWorkStateDaemon*Interval)的任务（覆盖 计算 / 派发 / 退款计算 / 退款扣豆 等多条流水），用乐观锁(originStatus=PROCESSING→targetStatus=UNDO)批量还原为"未处理"，使其下次 job 重新处理（兜底即时还原开关关闭或进程中断的卡单） | StatusDaemonWorkServiceImpl.refundCalcWork / refundDeductWork 等 | 高 |

---

## 配置开关/降级清单（开关名 + 作用）

> 开关受 DUCC 配置控制，作为 BR 的运行时门控。锚点为持有该开关的配置类方法。

| 开关 | 作用 | 锚点 |
|------|------|------|
| getWorkShoppingCalcSwitch | 购物送豆-计算 work 总开关 | DuccWorkerConfig.getWorkShoppingCalcSwitch |
| getWorkShoppingSendSwitch | 购物送豆-派发 work 总开关 | DuccWorkerConfig.getWorkShoppingSendSwitch |
| getWorkRefundCalcSwitch | 退款-计算 work 总开关 | DuccWorkerConfig.getWorkRefundCalcSwitch |
| getWorkIncomeBeansSwitch | 京豆发放接口总开关 | DuccWorkerConfig.getWorkIncomeBeansSwitch |
| isCloseJposService | 关闭发放接口（停发，返回成功不调用） | XmlConfig.isCloseJposService |
| isCheckOrderRefundSwitch | 计算时是否校验提前退款剔除（降级关=不校验） | DuccWorkerConfig.isCheckOrderRefundSwitch |
| isRebatePointsCalcSwitch | 多倍返计算降级开关 | DuccWorkerConfig.isRebatePointsCalcSwitch |
| isSendFinancialMqSwitch | 是否发财智对账 MQ | DuccWorkerConfig.isSendFinancialMqSwitch |
| getRefundFromSource | 允许触发剔除的退款来源白名单 | DuccWorkerConfig.getRefundFromSource |
| getShoppingOrderMqRepeatWrite/Read Acf/Hbase | 订单 MQ 防重表双写双读四开关 | DuccWorkerConfig.getShoppingOrderMqRepeat* |
| getWorkRefundAccountWriteAcf/Hbase | 退款台账双写开关（同关抛异常） | DuccWorkerConfig.getWorkRefundAccountWrite* |
| getFindOrderListSendAccountReadAcf/Hbase | 发豆台账双读开关（同关仅告警） | DuccJingBeanConfig.getFindOrderListSendAccountRead* |
| getActualBlackListCheckSwitch / getPredictBlackListCheckSwitch | 实返/预返黑名单校验降级（关=放行） | DuccJingBeanConfig.get*BlackListCheckSwitch |
| getOrderPredictBeansApiSwitch | 预返接口降级（关=返 0，code 1111） | DuccJingBeanConfig.getOrderPredictBeansApiSwitch |
| getSendJingbeansMoneyWarnRatio | 返豆价值占比报警阈值（默认 3） | DuccJingBeanConfig.getSendJingbeansMoneyWarnRatio |
| getSendRiskMonitorMqSwitch | 风控监控 MQ 发送开关 | DuccWorkerConfig.getSendRiskMonitorMqSwitch |
| getSendJingBeanBuWhiteList | 大盘返豆 BU 白名单 | DuccJingBeanConfig.getSendJingBeanBuWhiteList |
| isignoreOrgIdZero | orgId=0 是否抛弃 | DuccJingBeanConfig.isignoreOrgIdZero |
| getUserTotalScoreSwitch / getUserTotalScore | 京享值校验开关 / 阈值（默认 200） | XmlConfig.getUserTotalScore* |
| getWorkShoppingSendAtOnceReState / getWorkRefundAtOnceReState | 派发/退款失败是否即时还原（关=等守护 work） | DuccWorkerConfig.get*AtOnceReState |
| getWorkStateDaemon*Limit / *Interval | 状态守护抽数条数 / 卡单时间间隔阈值 | DuccWorkerConfig.getWorkStateDaemon* |
| getWorkRetryTimesConfig | 重试次数/退避参数(baseDelay/maxDelay/calcWorkRetryTimes) | DuccWorkerConfig.getWorkRetryTimesConfig |
| getWorkGreen/MaoTai/Wine/PlusScore…IncomeBeansSwitch | 各积分类型发放成功/失败模拟开关 | JposServiceImpl（各积分发放方法内） |
| blackListLocalCacheSwitch / getCacheSupportBigDataSwitch | 黑名单本地缓存开关 / 大数据分页开关 | BlackListSoaServiceImpl |

---

## 关联知识

- 职责边界 → responsibilities.md
- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 跨应用关系 → ../_overview.md
