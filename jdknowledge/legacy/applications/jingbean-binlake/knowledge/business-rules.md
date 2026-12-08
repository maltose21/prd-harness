# jingbean-binlake 业务规则（权威正文，已对代码验证）

> 本文件为 BR 权威副本（前缀 BR-BINLAKE）。domains/finance 只保留注册表/索引指向此处。
> 真源：~/jd-repos/jingbean-binlake（主模块 jingbean-binlake-web/service/common；-sy 宿迁；-jx 嘉兴为历史复制，已忽略）。
> 锚点列只写 ClassName.method（不写行号，避免 rot）；技术名仅作内部验证证据，PRD 输出不出现。
> 整体置信度：高。本仓代码可读且已逐文件核实。

## 归属说明

- 本仓所有 BR 均为"缓存回源 / 消息转发 / 逆向协调"的代码事实，**不含京豆核心发放/扣减/过期主逻辑**（归 jifen-soa / marketingbeans）。
- 回滚/退款最终落账经 JSF 调下游核心（交易回滚/查正向流水 → jingbean-core；（宿迁）直播回滚 → marketingbeans）；本仓 BR 描述的是查流水、过滤、签名、调用编排与逆向中间结果落库。

## 用户余额缓存回源（Balance Cache）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-01 | 账户余额回源只取 binlog 首行的 pin，再凭 pin 反查账户全量余额对象写缓存（非直接用 binlog 值），保证缓存=DB 真值 | JingbeanBalanceBinlakeMqMessageListener.handleMessage / AbstractBeanBalanceMessageListener.updateJingbeanCache | 高 |
| BR-BINLAKE-02 | 反查账户余额为空则抛异常触发 MQ 重试，不写空缓存（notNull 校验） | AbstractBeanBalanceMessageListener.updateJingbeanCache | 高 |
| BR-BINLAKE-03 | 用户余额缓存 Key=固定前缀 cache_jingBean_soa_customer_account_ + site + "_" + Base64(pin)；缓存时长取配置 customerBalanceCacheTime | AbstractBeanBalanceMessageListener.getCustomerKey / updateJingbeanCache | 高 |
| BR-BINLAKE-04 | 宿迁单元余额缓存为"额外双写"，受开关 isUnitBalanceJimDBWriteToSqOpen 控制；双写失败只记录告警不影响主流程 | AbstractBeanBalanceMessageListener.updateJingbeanCache | 高 |
| BR-BINLAKE-21 | Worker 京豆余额通知：当 amount==marketingAmount（账户全部余额都是营销豆、普通豆部分无变化）时直接 return 不刷缓存；否则反查刷新 | JingbeanBalanceWorkerMqMessageListener.handleMessage | 高 |

## 营销豆有序集合缓存维护（Marketing Bean ZSet）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-05 | 营销豆 state=1（NOT_USED，可用未用完）进 ZSet（分值=到期时间毫秒戳）并写单条 Hash；非 1（用完/过期/作废）从 ZSet 移除并删单条。**此逻辑由 Worker 营销豆变动通知触发，非营销豆表 binlog 触发**（binlog 监听只做过期任务+上限计数） | MarketingbeanBalanceWorkerMqMessageListener.handleMessage / AbstractBeanBalanceMessageListener.updateMarketingbeanCache | 高 |
| BR-BINLAKE-06 | 营销豆单条缓存 TTL=（到期时间−当前时间）秒 + 配置延迟 customerBalanceCacheDelayTime | AbstractBeanBalanceMessageListener.getExpiredTime | 高 |

## 过期任务分表写入（Expire Task）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-07 | 营销豆 state=1 才写过期任务，按到期日"_MMdd"分表（最多 366 张），years 取到期日的年份用于跨年区分 | MarketingbeanBalanceBinlakeMqMessageListener.insertExpireTask | 高 |
| BR-BINLAKE-08 | 过期任务插入前先查重，已存在则跳过；并发重复键（DuplicateKeyException / 含 Duplicate/UNIQUE KEY/PRIMARY KEY）被吞掉不报错，其余异常上抛重试（双层：listener + dao 均吞重复键，幂等） | MarketingbeanBalanceBinlakeMqMessageListener.insertExpireTask / ExpiredTaskServiceImpl.insert | 高 |

## 营销豆上限计数（Counter）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-10 | 上限计数 key=top_limit_+pin；INSERT 事件 +1；UPDATE 事件按状态迁移：非1→1 加1、1→非1 减1、1→1 与 非1→非1 都不变（仅这两个方向变更，不是无条件 ±1） | MarketingbeanBalanceBinlakeMqMessageListener.updateLimit | 高 |

## 交易明细转发（Transaction Detail）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-11 | 交易明细去重键=MQ_TRANSACTIONCODE_+transactionCode+pin：缓存命中即判为重复丢弃，否则发往下游明细 MQ。**注意：本类只 read 该 key，从不 write 回缓存**，去重命中靠其他写方/同 key 撞库，本类逻辑天然几乎都走"发送"分支 | TransactionDetailBinlakeMqMessageListener.handleMessage | 高 |
| BR-BINLAKE-12 | 仅在去重通过分支记录 24库×200表的 dbIndex/tableIndex 排查日志（dbIndex=hash%4800/200+1, tableIndex=hash%200+1），仅日志、不读写该 DB | TransactionDetailBinlakeMqMessageListener.handleMessage | 高 |

## 营销豆流水溯源（Marketing Bean Detail，主模块默认关闭）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-13 | 流水明细去重用 incr 计数（key=pin+beanId+transactionCode），计数>1 即重复跳过；处理异常时删除防重 key 以便重试，成功不删（保留作幂等） | MarketingBeanDetailBinlakeMqMessageListener.handleMessage | 高 |
| BR-BINLAKE-14 | 流水防重计数 TTL=1 小时（RedisType.MARKETING_BEAN_DETAIL_MQ_REPEAT=60*60） | RedisType | 高 |
| BR-BINLAKE-15 | 溯源映射：6(无感换货扣减)→5(无感换货发放)；2/3/4(扣减/回滚/过期)→1(正向发放)；1/5 返回本条码 | MarketingBeanDetailBinlakeMqMessageListener.getSourceTransactionCode | 高 |
| BR-BINLAKE-16 | 解析关键字段缺失（pin/businessId/transactionCode/beanId/operateType 任一空）抛异常重试；溯源来源查询空抛异常重试（迁移概率极低）；多条取最新第一条（评审确认无感换货无影响） | MarketingBeanDetailBinlakeMqMessageListener.handleMessage / getBeanIdTransactionCode | 高 |

## 活动规则缓存（Activity Rule）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-17 | 溯源流程内**读取**活动取自 Guava 本地缓存→未命中回源 JimDB→再未命中查 DB 并回写 JimDB；加载异常直接抛 IllegalArgument 减空指针（评审决策） | MarketingBeanDetailBinlakeMqMessageListener.getActivityRuleByBusinessId / ActivityCacheServiceImpl.getActivity | 高 |
| BR-BINLAKE-18 | 活动 Guava 本地缓存 TTL=60*3600 秒=216000 秒=60 小时（枚举注释写"一个小时"为代码自身误注，实际值为 60h）；JimDB 缓存 Key=MQ_ACTIVITY_CACHE_+活动ID、TTL=24 小时（24*60*60 秒）。注：原 KB 误称 JimDB TTL=60*3600 与控制器行号 | GuavaObjectType.ACTIVITY_CACHE / RedisObjectType.MQ_ACTIVITY_CACHE / ActivityCacheServiceImpl.setActivityRuleCacheToJimdb | 高 |
| BR-BINLAKE-44 | 活动规则表 binlog 变更：取 jing_bean_id 反查活动规则全量，写缓存 Key=ACTIVITY_RULES_KEY+活动ID（与 17/18 的 MQ_ACTIVITY_CACHE_ 是不同 key/不同路径）；jing_bean_id 为空跳过 | ActivityRulesBinlakeMqMessageListener.handleMessage | 高 |

## 近 N 天到期金额缓存（Expire Amount）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-19 | 到期金额缓存过期时间=到期日后1天最后一秒起、随机2小时内（防集中击穿）；写缓存失败抛 AppException 重试 | ExpiredMarketBeansBinlakeMqMessageListener.cacheDaysToComeExpiresBeansList / handleMessage | 高 |
| BR-BINLAKE-20 | 查询为空时构造金额 0 对象仍写缓存（避免穿透）；Key=固定前缀+{Base64(pin)}_yyyy-MM-dd | ExpiredMarketBeansBinlakeMqMessageListener.handleMessage / getDaysToComeKey | 高 |

## 交易回滚协调（Trade Rollback）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-22 | typeList 为空或不含京豆类型(6) 记录并返回；按订单号(businessBill1)+pin 查正向流水，空则返回 | JingbeanTradeRollbackMqMessageListener.handleMessage | 高 |
| BR-BINLAKE-23 | 按豆池 ID 过滤正向流水，受开关 rollBackBeanPoolIdUseListSwitch 控制用 beanPoolIdList(逗号列表)或单个 beanPoolId | JingbeanTradeRollbackMqMessageListener.handleMessage | 高 |
| BR-BINLAKE-24 | 过滤后为空抛异常重试；>1 条记录错误并返回（不冒险回滚，要求唯一命中） | JingbeanTradeRollbackMqMessageListener.handleMessage | 高 |
| BR-BINLAKE-25 | 回滚签名=MD5(callerId_businessId_pin_signatureKey).toLowerCase()；签名 Key 按开关从 signatureKeyList(JSON,按豆池取) 或单值 signatureKey 取 | JingbeanTradeRollbackMqMessageListener.buildCustomerTransactionRequestVo | 高 |
| BR-BINLAKE-26 | 回滚幂等：核心返回 SUCCESS(0000) 或已回滚(0008,RESPONSE_CODE_ROLLED_BACK_TRANSACTION) 视为成功；其他码抛异常重试 | JingbeanTradeRollbackMqMessageListener.handleMessage | 高 |

## 订单退款逆向退豆（Refund Reverse，主模块默认关闭）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-27 | 退款受降级开关 isRefundBusinessStatOpen 控制，关闭时整批 continue 跳过 | OrderRefundMqListener.onMessage | 高 |
| BR-BINLAKE-28 | businessType 须在配置 refundBusinessTypeList 内才解析为售后退款，逐条退货商品(refundWaresInfos)生成 RefundInfo | OrderRefundMqListener.isRefundBusinessType / createRefundInfo | 高 |
| BR-BINLAKE-29 | 退款防重键=REFUND_MQ_REPEAT_+退款id_订单号，incr>1 直接返回；TTL=1 小时；处理失败删 key 以便重试 | RefundStatServiceImpl.doMethod / RedisType.REFUND_MQ_REPEAT | 高 |
| BR-BINLAKE-30 | "提前退款"丢弃：订单无完成时间或退款时间早于完成时间→正常丢弃 | RefundStatServiceImpl.doMethod | 高 |
| BR-BINLAKE-31 | SKU 匹配支持"影分身"：订单详情按 productId 或 shadowSkuId 命中累加数量；命中=0(售后换新单)正常丢弃 | RefundStatServiceImpl.getNumFromOrderWithSku | 高 |
| BR-BINLAKE-32 | 退款豆池优先级=大盘返>核心>普通；大盘返额取购物返利 daPanFanNum(只取首条大盘流水)，核心/普通按 floor(流水额×退款数÷下单总数) | RefundStatServiceImpl.getReverseMap / calculateFinalAmount | 高 |
| BR-BINLAKE-33 | 最后一池强制吃尾差(remainRefundAmount=totalNum 累减后余额)，落点优先普通>核心>大盘；豆池配置缺失会致末池为负(需补配置) | RefundStatServiceImpl.getReverseMap | 高 |
| BR-BINLAKE-34 | 只统计命中"逆向豆池总列表"(reverseAllBusinessIdList)且发放额>0 的正向流水；购物返利非 0000(0007=提前退/其他异常)→0007丢弃、异常重试 | RefundStatServiceImpl.queryTransForRefundWithAdd / queryRefundByShoppingBean | 高 |
| BR-BINLAKE-35 | 逆向落库：防重码表+逆向信息表同一本地事务，重复键(DuplicateKey)回滚丢弃；其他异常上抛重试(幂等) | ReverseServiceImpl.insertReverseData | 高 |
| BR-BINLAKE-36 | 购物返利 0000 取数；0007 提前退返 null 丢弃；其他码抛异常重试 | RefundStatServiceImpl.queryRefundByShoppingBean | 高 |
| BR-BINLAKE-37 | 逆向落库分表=按 pin 小写后取模 200+1，4位补零(TableUtil.getTableIndexFull) | ReverseServiceImpl.buildReverseBusinessCodeVo / TableUtil.getTableIndexFull | 高 |
| BR-BINLAKE-45 | ➕ 大盘返/核心/普通豆池分类由三套配置列表确定：daPanFanBusinessIdList 命中→大盘，reverseCoreBusinessIdList 命中→核心，其余→普通 | RefundStatServiceImpl.buildCoreAndNormalDetailList | 高 |
| BR-BINLAKE-46 | ➕ 退款逆向不重算总额，以购物返利 totalNum 为退款上限，分配后剩余强制塞末池；逆向豆量分配为 long 向下取整，跨豆池累加同 key 合并 | RefundStatServiceImpl.getReverseMap / setMap | 高 |

## 宿迁单元化（Shuqian Unit）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-38 | （宿迁）过期临时表 insert→正式表事务内同步：先按条件查，无则 insert 有则 update，写成功(返回1)后删临时记录(不丢) | (sy)JingbeanExpireBinlakeMqMessageListener.dealInsert | 高 |
| BR-BINLAKE-39 | （宿迁）过期豆数为负则纠正为 0 后入库 | (sy)JingbeanExpireBinlakeMqMessageListener.dealColumnData | 高 |
| BR-BINLAKE-40 | （宿迁）直播回滚交易码=callerId_businessId_sn；签名 key 按豆池从 DUCC 配置 JSON 取；账户号=pointsType_tenantId；查不到流水即返回 | (sy)JingbeanZhiboRollbackMqMessageListener.handleMessage / buildAccountNo | 高 |
| BR-BINLAKE-41 | （宿迁）直播回滚多语言文案：消息含 userVisibleInfo 则按语种透传，否则回查 DB 消费侧多语言；幂等成功码=SUCCESS(0000)或REPEAT(0004) | (sy)JingbeanZhiboRollbackMqMessageListener.handleMessage / transformIntUservisibleInfoVoFromMap | 高 |
| BR-BINLAKE-42 | （宿迁）豆池比对：负豆池标记在则跳过；任一分库有豆池任务则抛异常下次重试；缓存与 DB 余额相等不覆盖；不等则覆盖并告警；余额≤0 打负豆池标记(10分钟)；豆池余额缓存永久有效 | (sy)PoolCompareMqMessageListener.handleCompareMessage | 高 |
| BR-BINLAKE-47 | ➕（宿迁）pin 卡号映射：insert/update 刷映射缓存(pin/buId/tenantId/pointsType/cardNo)，delete 已注释停用 | (sy)PinCardMappingBinlakeMqListener.dealInsert / dealDelete | 高 |

## 缓存 Key 与分片 / 运维入口（Cache Key & Ops）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------|------|--------|
| BR-BINLAKE-43 | 营销豆缓存 Key 按 {pin} 分片：ZSetKey=#[abs(hash)%表数+1]_{pin}，单条={pin}:bean_[id]，表数取配置 dbrule.tableNumber=200 | RuleKeysUtil.getZSetKeyByPin / getMarketingKeyByPin | 高 |
| BR-BINLAKE-48 | ➕ 提供退款运维补偿入口：手动触发退款(doRefundMQ)、逆向表查/插/删、查订单/流水/购物返利、查回滚豆池与签名 key；逆向分表统一按 pin%200 | RefundInfoController / MarketingBeanDetailController | 高 |

---

## 配置开关 / 降级（开关名 + 作用 + 默认）

| 开关/配置 | 作用 | 默认 | 锚点 |
|-----------|------|------|------|
| isUnitBalanceJimDBWriteToSqOpen | 用户余额是否额外双写宿迁缓存 | false | XmlConfig |
| isRefundBusinessStatOpen | 退款逆向总降级开关，关则整批跳过 | true | XmlConfig |
| rollBackBeanPoolIdUseListSwitch | 回滚豆池用多豆池列表还是单豆池 | false | XmlConfig |
| refundBusinessTypeList | 退款消息类型白名单 | "" | XmlConfig |
| reverseAllBusinessIdList | 退款逆向全部豆池(过滤) | "" | XmlConfig |
| reverseCoreBusinessIdList | 退款逆向核心豆池(中优先级) | "" | XmlConfig |
| daPanFanBusinessIdList | 退款大盘返/聚宝盆豆池(最高优先级) | "" | XmlConfig |
| beanPoolId / beanPoolIdList | 结算回滚目标豆池(单/多) | - | XmlConfig |
| signatureKey / signatureKeyList | 回滚签名密钥(单/JSON多豆池) | - | XmlConfig |
| customerBalanceCacheTime / DelayTime | 余额缓存时长 / 营销豆单条 TTL 延迟 | - | XmlConfig |
| dbCount | 监听库数量 | - | XmlConfig |
| isNotUseCacheFlag | 是否完全不使用 JimDB 缓存 | - | XmlConfig |
| dbrule.tableNumber | 营销豆缓存分片表数 | 200 | important.properties / RuleKeysUtil |

> 默认关闭的在线消费监听（spring 注释）：退款 MQ、营销豆明细 MQ、（宿迁）pin 卡映射；分析在线生效性时必须确认开关。
