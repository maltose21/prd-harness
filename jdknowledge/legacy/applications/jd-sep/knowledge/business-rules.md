# jd-sep 业务规则（权威正文 / 代码真相层）

> 本文件为 jd-sep 应用 BR 权威副本。domains/finance 只保留注册表/索引指向此处。
> 来源：jd-sep 源码逐行确认（~/jd-repos/jd-sep，2026-06-29 全量重核）。锚点列只写 `ClassName.method`，不写行号（行号会随代码漂移）；行号证据已在重核时核对，本文件不保留。
> BR ID 前缀 **BR-SEP-**（jd-sep 为 BR-SEP- 正主，三位补零编号 001..037）。曾与 `applications/point-shop-sep`（域 mall）旧两位编号冲突，已由中央 BR 前缀裁决隔离（point-shop-sep 改用 BR-PSS-）。与 BR-INC/CSM/BAL/POP/ACT 无重叠。
> **归属边界**：本仓是京豆消费方，所有 BR 描述的是"SEP 如何调用京豆"，**不是京豆余额/有效期/记账口径本身**。涉及京豆退豆有效期（BR-SEP-021）需与京豆域 reverse-semantics（回滚/逆向退豆/过期三语义闸）交叉校验，不在 sep 域单方面定论。
> **两条调京豆路径（关键架构事实，见 BR-SEP-029）**：①**旧路径**=SevenFreshSupplier / JdGreenScoreServiceImpl / JingBeanServiceImpl(web-client)，直连京豆 JPOS（jingBeanJsfFacade），用双成功码 0000/0004 判定；②**新路径**=JingDouSupplier → ScoreAdapterNewSupplier，走**积分中台 ScoreSupplierService**（supplier=POINTS），用 `ApiResult.isSuccess()` 判定。两条路径由 DUCC 开关 `scoreNewSupplier` 切换。下列规则注明所属路径，勿混淆。

## 调京豆通用契约（消费方核心：幂等/签名/渠道/场景/多租户）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEP-001 | **成功判定分两类，勿一概而论**：①**写操作（扣减/发放/回滚）旧路径**——京豆返回成功码 `0000`（且 data 非空）或幂等码 `0004` 均视为成功（重复请求安全）；②**查余额旧路径**——只认 `0000` 且 data 非空，**不接受 0004**；③**新路径（积分中台/发豆 facade）**——以 `ApiResult.isSuccess()` / `JingBeanResultCode.isSuccess(code)` 判定，不直接比对 0000/0004 字面量。 | SevenFreshSupplier.operationScore / SevenFreshSupplier.getUserScore；JdGreenScoreServiceImpl.operationScore；JingBeanFacadeServiceImpl.incomeBeans；ScoreAdapterNewSupplier.operationScore | 高｜[代码验证] |
| BR-SEP-002 | **写操作以兑换单 uuid 为幂等键**：扣减/发放传兑换单 uuid 作为流水号(sn)，重复请求命中京豆幂等返 0004。查余额的 sn 用随机 uuid（非幂等键）。 | SevenFreshSupplier.buildRequest；JdGreenScoreServiceImpl.operationScore；ScoreAdapterNewSupplier.buildScoreOperateParam | 高｜[代码验证] |
| BR-SEP-005 | **京豆扣减与发放是两个独立接口**：操作类型为"增加"走发放接口(incomeBeans)、否则走扣减接口(consumeBeans)，故入参的操作类型枚举（OperationTypeEnum）在京豆场景下无实际分流意义，仅决定调哪个接口。 | SevenFreshSupplier.operationScore | 高｜[代码验证] |
| BR-SEP-006 | **京豆请求签名规则**：签名 = MD5(调用方编号_业务编号_用户pin_密钥)，即 `md5Hex(callerId + "_" + businessId + "_" + pin + "_" + key)`。三条调用路径签名算法一致。 | SevenFreshSupplier.buildRequest；JingBeanServiceImpl.buildRequest；JingBeanFacadeServiceImpl.signatureOfMd5Hex | 高｜[代码验证] |
| BR-SEP-007 | **多租户豆池匹配键因路径而异，无匹配时三路径错误文案各不相同**：①**七鲜（SevenFresh）**——仅按 `businessGroup` 从 DUCC 京豆租户配置列表匹配第一条，**不按豆类型(pointsType)过滤**；无匹配时配置 Map 保持为空，后续取值触发 NPE 被本方法 try/catch 兜底，抛 RuntimeException"操作七鲜积分时，构造请求对象失败！"。②**青绿**——按 `businessGroup` + `pointsType` 双键过滤；其 orElseThrow"no pool config..."在本方法 try 内被同一 catch 吞掉并重抛，对外**实际抛** RuntimeException"操作青绿积分时，构造请求对象失败！"（不暴露 no pool config）。③**web-client 查询**——同为双键过滤，但匹配发生在独立方法 getJingbeanConfigMapByPointsType（未被 try/catch 包裹），无匹配时直接上抛 RuntimeException"no pool config for businessGroup:...,pointsType:..."。三者均为 RuntimeException 但文案互异，勿统一为"no pool config"。 | SevenFreshSupplier.buildRequest；JdGreenScoreServiceImpl.buildRequest；JingBeanServiceImpl.getJingbeanConfigMapByPointsType | 高｜[代码验证] |
| BR-SEP-008 | **青绿端固定豆类型=10（青绿能量新）**：青绿余额/流水查询固定使用 `POINTS_TYPE_JD_GREEN_NEW = 10`，源码中"全部(pointsType==0)汇总"分支因常量恒为 10 而不可达（死分支）。 | JingBeanServiceImpl.getUserScore（POINTS_TYPE_JD_GREEN_NEW） | 高｜[代码验证] |
| BR-SEP-009 | **京豆是 6 种积分渠道之一**：渠道适配 supplier 枚举=HTTP(1)/JSF(2)/积分中台(3)/积分中台新(4)/互动工坊(5)/**京豆(6, handlerId=jingDouSupplier)**。 | ScoreChannelSupplierEnum | 高｜[代码验证] |
| BR-SEP-010 | **京豆渠道场景白名单（含 null 放行）**：京豆渠道仅允许 默认(1)/积分兑换(2)/运营手动发放(7)/运营手动扣减(8) 四种场景，**或场景为 null 时也放行**；其余场景查询返 0、操作返 null（拒绝）。 | JingDouSupplier.checkScoreScenePermission | 高｜[代码验证] |
| BR-SEP-011 | **新旧 Supplier 由开关切换**：是否走新版渠道由 DUCC 开关 `scoreNewSupplier` 控制；开关开则按渠道 supplier 字段(handlerId)经 Spring 容器反射取对应 Bean（getSupplier），开关关走 `old*` 兼容分支。无渠道配置时回退硬编码 Supplier(channelId=-1)。 | SupplierHolder.getUserScore / SupplierHolder.getSupplier | 高｜[代码验证] |
| BR-SEP-029 | **京豆两条调用路径走向不同后端**：①**旧路径**（SevenFresh/JdGreen/JingBeanService）直连京豆 JPOS（jingBeanJsfFacade.consume/income/rollback/balanceBeans）；②**新路径**（JingDouSupplier 继承 ScoreAdapterNewSupplier）调**积分中台 ScoreSupplierService**（getSupplier 返回 ScoreSupplierEnum.POINTS），由中台再转京豆。新路径回滚两步法/幂等键封装在中台入参里，SEP 不再自己拼 0000/0004。 | JingDouSupplier.getSupplier；ScoreAdapterNewSupplier.operationScore / rollBackScore | 高｜[代码验证] |
| BR-SEP-032 | **操作账号优先用兑换单的 scoreAccount，缺省回退 userPin**：所有积分操作（查/扣/发/回滚）取 `exchange.scoreAccount`；为空时打 warn 日志并改用 `exchange.userPin`。决定豆操作落在哪个账号上。 | ScoreAdapterNewSupplier.getScorePin；SupplierHolder.getScorePin | 高｜[代码验证] |

## 回滚 / 冲正（兑换失败 / 取消）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEP-003 | **回滚=先扣减再回滚两步法（旧路径）**：回滚时先用兑换单 uuid 再调一次扣减（确认已扣减/命中幂等 0004），成功后才用**新随机 uuid**调回滚接口（rollbackeBeans），但回滚接口的 sn 仍显式设回兑换单 uuid。任一步失败则整体回滚失败。 | SevenFreshSupplier.rollBackScore；JdGreenScoreServiceImpl.rollBackScore | 高｜[代码验证] |
| BR-SEP-004 | **回滚走专用"回滚二级业务编号"区分台账**：回滚请求把二级业务编号替换为配置中的 `rollBackSecondBusinessId`（旧路径从 DUCC 京豆租户配置取；web-soa 发豆/豆池路径另有 application.properties 的 `jingBean.rollbackSecondBusinessId`，两套配置源不同勿混）。若兑换扩展字段显式带了 rollback 专用 secondBusinessId 则优先用它。 | SevenFreshSupplier.buildRequest；JingBeanServiceImpl.buildRequest；JingBeanProperties（rollbackSecondBusinessId，web-soa 配置源） | 高｜[代码验证] |
| BR-SEP-016 | **兑换失败触发积分回滚需店铺开关**：兑换失败后是否插入积分回滚任务由店铺"是否扣减积分"开关(scoreOptFlag, SwitchStatusEnum.isOpen)决定；开则插 SCORE_ROLLBACK 任务并把扣减状态置为"待回滚"(WAIT_ROLL_BACK)。 | ExchangeServiceImpl（scoreOptFlag / WAIT_ROLL_BACK 落任务） | 高｜[代码验证] |
| BR-SEP-017 | **回滚是否复用同一 uuid 由业务组配置**：`businessGroup.optSameUuid==1`（且 channelId≠-1）时扣减与回滚用同一 uuid（如对接 CRM 场景），否则回滚任务用新 uuid。 | ExchangeServiceImpl（OptSameUuid 判定处） | 高｜[代码验证] |
| BR-SEP-018 | **积分回滚任务幂等前置校验**：回滚处理前先判扣减状态——已回滚(HAS_ROLL_BACK)直接置任务成功返回；**必须严格处于"待回滚"(WAIT_ROLL_BACK)** 才执行(checkState)，否则抛异常。 | ScoreRollBackHandler.doBusiness | 高｜[代码验证] |
| BR-SEP-019 | **回滚成功后状态机推进**：回滚成功置扣减状态 待回滚→已回滚(HAS_ROLL_BACK)；若兑换单处于"取消中"(CANNEL_PROCESSING)且支付方式为积分(PayType=SCORE)，则同步把兑换单置为"已取消"(HAS_CANNEL)。更新带乐观锁(oldScoreOptStatus/oldStatus)。 | ScoreRollBackHandler.updateExchangeScoreToHasRollBack | 高｜[代码验证] |
| BR-SEP-020 | **取消兑换的回滚类型分流（防权益误作废）**：取消支持 全回滚(回滚积分+作废权益,code=0,ALL) 与 仅回滚积分(code=1,ONLY_ROLLBACK_BEANS)；允许值仅 {0,1}，传其他值抛"类型不支持"。仅回滚积分必须命中 DUCC 配置 `shopExchangeWareIdMap` 按 businessType→商品类型白名单，否则抛"未命中白名单"。 | RollBackTypeEnum；CancelExchangeServiceImpl.checkCanCancel | 高｜[代码验证] |
| BR-SEP-021 | **积分回滚有效期类型枚举（统一/原有效期）**：定义 统一有效期=1(UNION) / 原有效期=2(ORIGIN)，含义为回滚补发京豆按哪种到期口径。⚠️ 枚举在本仓已定义，但其在 jd-sep 回滚链路中的实际接线点未在本仓坐实，**京豆退豆有效期真相在京豆域**，需与 reverse-semantics 三语义闸交叉校验。 | ScoreRollbackTypeEnum | 待验证（枚举已定义，调用接线未坐实） |
| BR-SEP-024 | **发放回滚 vs 消费回滚操作类型区分（新路径）**：消费回滚(rollBackScore)把 operateType 置为"消费"(SCORE_OPERATE_TYPE_CONSUME)，发放回滚(rollBackAddScore)置为"发放"(SCORE_OPERATE_TYPE_INCOME)，二者调同一中台 rollBackScore 接口但语义不同。 | ScoreAdapterNewSupplier.rollBackScore / rollBackAddScore | 高｜[代码验证] |
| BR-SEP-035 | **SaaS 版回滚成功后追加双流水**：回滚成功且当前为 SaaS 运行版本(currentRunningVersionSaaS)时，额外写两条记录——用户积分流水(operateType=回滚) + 积分变更记录(changeType=消费回滚 CONSUME_ROLLBACK)；非 SaaS 不写。写流水失败仅记错误日志，不回滚回滚结果。 | ScoreRollBackHandler.addUserUserScoreFlow / addScoreChange | 高｜[代码验证] |
| BR-SEP-036 | **回滚场景与文案按触发来源路由**：回滚任务的积分场景——RfType 为 兑换(EXCHANGE)/兑换过期(EXCHANGE_EXPIRE) 时用"积分兑换"场景，否则用"默认"场景；当 RfType=兑换过期时备注用固定文案(PARKING_EXCHANGE_EXPIRE)，其余备注为空。 | ScoreRollBackHandler.getScoreScene / getRemark | 高｜[代码验证] |

## 积分换豆（京豆作为可兑换商品发放）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEP-012 | **"京豆"作为可兑换商品类型 code=18**：京豆商品(JING_BEAN)对应发豆任务 SEND_JING_BEAN，**不可取消**(CANNOT_CANCEL)，落自定义商品表 se_ware_custom。 | ExchangeWareTypeEnum（JING_BEAN） | 高｜[代码验证] |
| BR-SEP-013 | **发豆任务类型 code=22**：SEND_JING_BEAN 任务类型值=22，handler=sendJingBeanHandler，失败次数阈值(failCount)=4。 | TaskTypeEnum（SEND_JING_BEAN） | 高｜[代码验证] |
| BR-SEP-014 | **发豆失败不阻塞任务、转兑换失败结果**：发豆接口失败时仍把发豆任务标记为已处理(SUCCESS)，但落一条兑换结果任务(DEAL_EXCHANGE_RESULT)携 PRODUCE_FAILED + 原因码 FAIL_SEND_JING_BEAN，由结果任务驱动后续库存/积分回滚；发豆成功则结果任务携 PRODUCE_SUCCESS。 | SendJingBeanHandler.doBusiness / persistExchangeResultTask | 高｜[代码验证] |
| BR-SEP-015 | **发豆金额=每件发豆数(perWareNumber)，无乘法**：发豆金额直接取商品自定义配置的"每件发豆数"(se_ware_custom.per_ware_number)，**代码未做"×件数/×数量"乘法**；uuid 取兑换单 uuid，业务字段1=兑换单ID、字段2=商品业务ID。 | SendJingBeanHandler.buildJingBeanIncomeParam | 高｜[代码验证] |
| BR-SEP-025 | **京豆商品上架强校验豆池有效**：配置"京豆"商品时实时调豆池查询接口(queryBeanPoolInfo)，豆池信息或余额查询失败均抛"无商品"错误(ERROR_CODE_NO_WARE)，阻断上架。 | WareCustomAddHandler.fillJingBean；JingBeanFacadeServiceImpl.queryBeanPoolInfo | 高｜[代码验证] |
| BR-SEP-026 | **京豆发放备注默认值与可见性**：发放备注为空时默认"积分兑换京豆"；userVisible 控制用户在"我的京豆"是否可见（"1"=展示，非"1"=不展示，默认"1"）；platformSource 默认 3(手机端)、accountGroup 默认 2(全品类)、orgId 默认 "6"。 | JingBeanFacadeServiceImpl.incomeBeans；JingBeanIncomeParam | 高｜[代码验证] |
| BR-SEP-033 | **中台入参 businessBill1 来源分流**：新路径拼中台操作/回滚入参时——兑换单有 id 则 businessBill1=`exchangeId_`+兑换单ID；无 id 但扩展字段带积分计划ID则=`scorePlanId_`+计划ID；businessBill2 恒为商品业务ID(wareBusinessId)。 | ScoreAdapterNewSupplier.buildScoreOperateParam / buildScoreRollBackParam | 高｜[代码验证] |

## 余额 / 流水 / 即将过期查询

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEP-022 | **过期积分查询固定租户上下文**：查询即将过期京豆时固定 tenantId=1024、buId=301（UniformBizInfo），豆类型按业务类型映射(getPointsTypeByBusinessType)，映射不到抛异常；返回逐到期日明细 + 汇总过期总额。 | JingBeanServiceImpl.queryUserExpireScoreDetailList | 高｜[代码验证] |
| BR-SEP-023 | **过期日缺省取当年年底（新路径适配层）**：积分中台适配层把过期明细转 DTO 时，若中台未返回过期时间(expireTime 为空)，默认到期日取当年最后时刻(getYearLastTime)。 | ScoreAdapterNewSupplier.buildResult（ScoreExpireDetail） | 高｜[代码验证] |
| BR-SEP-031 | **豆池信息查询是"信息+余额"两段调用、均成功才返回**：豆池查询先调豆池信息接口(queryBeanPoolInfo)再调豆池余额接口(queryBeanPoolBalance)，**任一段返回失败码或空数据都抛"无商品"错误**；成功后合并为豆池 DTO（含营销豆标识 isMarketing、有效期天数 effectiveDays、起止日、发行量、当前/总余额、一二级部门）。 | JingBeanFacadeServiceImpl.queryBeanPoolInfo / queryBeanPoolBalance | 高｜[代码验证] |
| BR-SEP-034 | **流水明细查询缺省时间窗=近365天**：新路径查积分流水明细时，若未传起始日期，默认起始=当前往前 365 天、截止=当前；分页与明细类型透传。 | ScoreAdapterNewSupplier.buildScoreQueryDetailParam | 高｜[代码验证] |
| BR-SEP-037 | **青绿余额查询按豆池配置逐池求和**：青绿端查余额时按 businessGroup 取配置（pointsType 恒为 10），对命中的豆池配置逐条调京豆查余额并累加求和；任一池返回空则整体抛"查询用户积分失败"。 | JingBeanServiceImpl.getUserScore | 中｜[代码验证]（求和分支为单池，因 pointsType 固定 10） |

## 事务隔离 / 任务重试告警 / 权限位 / 风控配置

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-SEP-027 | **积分操作独立新事务 + 早退场景分布在不同方法**：发放/扣减/回滚/发放回滚均独立新事务(@Transactional REQUIRES_NEW)；**冻结(FREEZE)→发放方法早退**、**过期(EXPIRED)→扣减方法早退**、**驳回冻结(REJECT)→发放回滚方法早退**，三者均直接 return 不调中台；发放方法仅 INCOME/解冻(UN_FREEZE) 才调，发放回滚仅 INCOME_ROLLBACK 才调；普通消费回滚(rollBackScore)无场景早退、恒调中台。 | DataWalletScoreServiceImpl.operationAddScore / operationSubScore / operationRollBackAddScore / rollBackScore | 高｜[代码验证] |
| BR-SEP-030 | **异步任务失败重试与分级告警**：每种任务类型带失败阈值 failCount（京豆相关 SEND_JING_BEAN/SCORE_ROLLBACK/STOCK_ROLLBACK/DEAL_EXCHANGE_RESULT 均=4）；执行失败时累加失败计数，`failTimes+1 >= failCount` 则置任务"已达最大失败"(FAIL_TO_MAX)不再重试；当 `failTimes > failCount/2`（过半）触发业务告警(Profiler.businessAlarm，key 按任务类型)。 | TaskEventProcessor.handleResult / monitorErrorTask；TaskTypeEnum | 高｜[代码验证] |
| BR-SEP-028 | **京豆接口权限位与风控级别由配置约束（web-soa 发豆/豆池路径）**：JingBeanProperties(@Value 自 application.properties) 含权限位 permission(1增/2扣/3查余额/4查明细/5强扣/6回滚/8明细)、风控级别 riskLevel(31=白名单)、单笔发放阈值 issueThresholdNumber(=0 不限)、发放量预警值 thresholdNum(=0 不判)、营销豆标识 isMarketing(1=营销豆池)、调用鉴权 appId/token（"防止其他人调用该接口"）、一二级部门 firstDeptId/secondDeptId。 | JingBeanProperties | 中｜[代码验证]（属性定义清晰，运行期取值依赖部署配置） |

## 置信度与边界说明

- **整体置信度 high**：京豆四大操作（查/扣/发/回滚）+ 幂等 + 多租户配置 + 状态机 + 新旧双路径 + 任务重试告警均逐方法确认，锚点经 codegraph 解析确认存在。
- **待验证项**：BR-SEP-021（ScoreRollbackTypeEnum 枚举已定义，但在 jd-sep 回滚链路的实际接线点未在本仓坐实，京豆退豆有效期口径在京豆域）。
- **中置信项**：BR-SEP-028（web-soa 权限/风控属性定义清晰但运行期值依赖部署配置）、BR-SEP-037（求和逻辑存在但 pointsType 固定 10 致多池分支实际为单池）。
- **双路径提醒**：旧路径（SevenFresh/JdGreen/JingBeanService）直连京豆 JPOS，新路径（JingDouSupplier→ScoreAdapterNewSupplier）走积分中台。审阅 BR 时务必区分（BR-SEP-029）——双成功码 0000/0004 仅是旧路径语义。
- **跨域边界**：京豆余额/有效期/分桶/营销豆vs普通豆的**最终记账规则在京豆服务侧**（jifen-soa/marketingbeans/JPOS），本仓仅为消费方。BR-SEP-021/004 的退豆台账口径需与京豆域 reverse-semantics（回滚=还原 vs 逆向退豆=按有效期补偿新发 vs 过期=失效）交叉校验。
