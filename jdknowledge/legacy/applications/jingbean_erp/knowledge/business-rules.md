# jingbean_erp 业务规则（权威正文）

> 本文件为 BR 权威副本（jingbean_erp 持有的预算管控代码真相）。domains/finance 只保留注册表/索引指向此处。
> 来源：~/jd-repos/jingbean_erp 源码逐文件核实（codegraph + Read），2026-06-29 全量重建。
> 锚点列为 `ClassName.method`（去行号，避免代码漂移失效），仅作内部验证证据，PRD 输出全文业务语言。
>
> BR ID 分组（前缀语义）：
> - `BR-BGT-*` 豆池预算（创建/追加/调拨/审批/过期/比对/修改）
> - `BR-AUTH-*` 调用方注册与接口级授权/权限
> - `BR-CACHE-*` 豆池余额缓存管控
> - `BR-ALARM-*` 豆池阈值报警
> - `BR-CML-*` 商业化预算配置（commercialization：使用规则 UseRule / 积分类型 PointInfo）
> - `BR-JOB-*` 定时任务（明细清理保留期）
>
> 前缀避免冲突说明：本仓为 budget 域，商业化配置子模块原用 `BR-MALL-` 前缀，2026-06-26 中央裁决统一改为 `BR-CML-`，`BR-MALL-` 释放给 mall 域真正应用。

---

## 豆池预算（Budget Pool）— BR-BGT

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-BGT-001 | 创建豆池入参强校验：操作人ERP/初始额度/一级业务类型/业务名称/起止日期/申请日期/一二级部门id+名称/类型名/子类型名/启用池状态 共14项，按 if-else 顺序逐项短路返回，缺一即失败返回失败码。 | JingbeanServiceImpl.createActivity | 高 |
| BR-BGT-002 | 营销属性默认值：是否营销豆不传默认0（普通活动）、营销有效天数不传默认0；此回填无开关、无条件，始终生效。 | JingbeanServiceImpl.createActivity | 高 |
| BR-BGT-003 | 默认值回填开关：站点/积分类型/租户为空时仅当 defaultSwitch 开才回填（站点=301/积分类型=0/租户=1024）；查询场景（queryBusinessAccounts）当开关关闭时三者必填，否则失败。 | JingbeanServiceImpl.createActivity / JingbeanServiceImpl.queryBusinessAccounts | 高 |
| BR-BGT-004 | 调拨幂等：调拨先以传入 uuid 插防重表，重复触发主键冲突抛 DuplicateKeyException → 整体回滚并返回"防重未通过"。幂等键为调用方提供的确定性 uuid（非随机）。 | JingbeanManagerServiceImpl.allocatBalance / JingbeanServiceImpl.allocatBalance | 高 |
| BR-BGT-005 | 单次调拨金额上限 2000000000，超过直接拒绝返回"转移金额不能大于 2000000000"（在事务/防重之前先校验）。 | JingbeanServiceImpl.allocatBalance | 高 |
| BR-BGT-006 | 调拨 VO 自校验：uuid 非空、操作人ERP 非空、源池非空、目标池非空、调拨金额非空且 >0，任一不满足返回对应错误信息。 | AllocatBalanceRequest.validateProperties | 高 |
| BR-BGT-007 | 调拨事务原子：同一 @Transactional 内完成 插防重表 + 源池扣减 + 目标池追加 + 写源/目标双向明细；源池扣减返回0行抛异常、目标追加失败抛异常，整体回滚。 | JingbeanManagerServiceImpl.allocatBalance | 高 |
| BR-BGT-008 | 源池扣减DB保护：仅当 `Balance-扣减额>=0` 才更新（行级条件，DB层防扣成负+并发安全），命中0行视为余额不足回滚。 | BusinessAccount.xml subtractBalance | 高 |
| BR-BGT-009 | 额度追加DB保护：Balance 与 TotalBalance 同步累加，要求 `TotalBalance+追加额>=0`，并重置 AlarmStatus=0（追加后恢复可报警）。 | BusinessAccount.xml appendJingbean | 高 |
| BR-BGT-010 | 审批四态：通过=2、驳回=3、修改通过=4，申请=1为隐式初始态。通过状态2由审批动作层请求绑定传入（approve()内 setStatus(2) 已注释），驳回由 cancel() 置3，修改通过由 update() 置4。 | ApprovalServiceImpl.approve / ApprovalServiceImpl.cancel / ApprovalServiceImpl.update / ApprovalAction.approve | 高 |
| BR-BGT-011 | 审批通过/修改通过事务化同步豆池：先 updateBusinessAccounts 追加，追加失败（无记录）则 addBusinessAccounts 新建；审批记录更新失败则不动豆池并整体回滚。 | ApprovalServiceImpl.synchOperate | 高 |
| BR-BGT-012 | 申请新增事务：生成交易号 bizNo 作 uuid + 写审批记录 + 逐条写部门分摊明细，同一手动事务内；异常整体回滚。 | ApprovalServiceImpl.add | 高 |
| BR-BGT-013 | 豆池过期可配置：过期单位 1天/2周/3月/4季度/5年（合法性可校验），过期设置类型 1=使用入参自定义（配合 expire_rule corn 规则），三字段随创建落库。 | ExpireUnitEn / ExpireSettingTypeEn / BusinessAccount.xml addBusinessAccount | 中 |
| BR-BGT-014 | 创建/追加/调拨触发异步发余额比对MQ（poolCompareTopic）；用 mqExecutor 线程池执行，单条消息最多重试 5 次（MAX_ERROR_TRIES=5），成功即 break。调拨对源池、目标池各发一条。发送时点不统一：创建在 DB 成功生成豆池id后发；追加/调拨在 DB 操作之前先发（与豆池写入异步并行，不保证 DB 已落库），属代码现状非严格"成功后"。 | JingbeanServiceImpl.sendPoolCompareMessage / appendJingbean / allocatBalance | 高 |
| BR-BGT-015 | 豆池修改：按豆池id动态更新起止日期/操作人/报警邮箱电话/强制余额/启用状态/一二级部门/营销标识与有效天数/关联普通池/积分类型/名称/描述/报警阈值；businessId 为空或0直接拒绝（"Business id is illegal"）；无DB余额扣减保护（仅元数据修改）。 | JingbeanManagerServiceImpl.modifyBusiness / BusinessAccount.xml modifyBusiness | 高 |
| BR-BGT-016 | 追加额度入参强校验：申请人ERP/申请额度/豆池id 任一为空即短路返回失败（vo为null统一返回"param is null"）；DB 追加返回 false（id不存在）返回"param id=X 不存在"；成功后 jimdb 缓存按申请额度自增。 | JingbeanServiceImpl.appendJingbean | 高 |
| BR-BGT-017 | 创建时部门分摊为只写登记非计算：deptList 逐条转 BeansPoolShare（部门id/名称/分摊比例percent/状态state/积分类型/租户/站点/组织），以豆池id为uuid写 beanPoolShare 表；分摊比例percent由调用方传入（SQL 绑定 #percent#），但状态state在建池 SQL 中写死为 0（初始态）——service 层 createActivity 虽 setState(入参) 而 addPoolShare SQL 忽略该字段恒写 0，故入参 state 在 create 路径不生效；系统不做分摊计算或求和校验（PoolShareServiceImpl 为空死类，无分摊计算逻辑）。注：DAO createActivity 内 try-catch 吞异常仅记日志，分摊明细写入失败不阻断豆池主记录返回。 | BusinessAccountDaoImpl.createActivity / BusinessAccount.xml addPoolShare | 中 |

---

## 调用方注册与接口级授权（Authorization）— BR-AUTH

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-AUTH-001 | 调用方注册唯一：callerErp 已注册则返回原 callerId 不重复创建（注册幂等）；未注册才新建。 | JingbeanServiceImpl.createCallerManage | 高 |
| BR-AUTH-002 | 业务授权组合唯一：callerId+businessId 已存在（count>0）则拒绝重复授权；callerErp 无对应 callerId 则报"无匹配 callerId"。 | JingbeanServiceImpl.createCallerBusiness / JingbeanManagerServiceImpl.checkCallerBusiness | 高 |
| BR-AUTH-003 | 授权密钥加密：授权 key 全程 DES3-ECB 加密存库、读取时解密；创建授权用随机 UUID 去横杠后加密生成（非确定性，仅作密钥用途）。 | JingbeanManagerServiceImpl.createCallerBusiness / JingbeanManagerServiceImpl.getAuthorizeKey | 高 |
| BR-AUTH-004 | 授权/改授权至少勾选一个接口权限位，否则失败（"at least only have an authorize"）；勾选位按"\|"拼成已授权码串落库。 | JingbeanServiceImpl.authoritySetting / JingbeanServiceImpl.checkAuthorityInterface | 高 |
| BR-AUTH-005 | 接口级权限校验：按 callerId+businessId(+site) 查授权，方法名经 InterfaceAuthorityEn 映射权限码，把已授权串按"\|"拆分逐一比对，命中返回放行否则拒绝；callerId/businessId 为空抛参数非法，methodName 为空抛参数非法。 | BeanPoolQueryJsfServiceImpl.checkAuth / InterfaceAuthorityEn.getByMetohName | 高 |
| BR-AUTH-006 | 授权信息二级缓存：Caffeine 本地缓存（最大10240，写后120秒过期）+ JimDB（7200秒），按 `site_businessId_callerId` 组键；本地未命中加载 JimDB，再缺加载DB并解密回填 JimDB。 | CallerBusinessServiceImpl.callerBusinessCache / CallerBusinessServiceImpl.queryCallerBusiness | 高 |
| BR-AUTH-007 | 权限码映射存在历史冲突：InterfaceAuthorityEn 中 freeze/warmFreeze=17、cancelFreeze=18，而 ConstantUtil.INTERFACE_FREEZE=25、INTERFACE_CANCEL_FREEZE=25、INTERFACE_QUERYINCOMECONSUME=17、INTERFACE_checkBeanExpired=18。设置位用 ConstantUtil(25)、校验位用 InterfaceAuthorityEn(17/18)，冻结类权限校验与设置口径不一致存在错配风险。 | ConstantUtil / InterfaceAuthorityEn | 高 |

---

## 豆池余额缓存（Balance Cache）— BR-CACHE

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-CACHE-001 | 缓存扣减后为负 → 立即等额回补(incrBy 还原)并返回"超出豆池余额"码(0006)，不真扣；decr返回null则返回扣减失败码(0004)。 | PoolBalanceCacheServiceImpl.decrPoolBalanceCache | 高 |
| BR-CACHE-002 | 缓存增加/扣减入参校验：豆池业务标识非空且金额 >0，否则参数非法码(0003)；增加 incr 失败返回缓存增加失败码(0005)。 | PoolBalanceCacheServiceImpl.checkIncrPoolBalanceParameters / PoolBalanceCacheServiceImpl.checkDecrPoolBalanceParameters | 高 |
| BR-CACHE-003 | 缓存查询 miss → 触发 businessAlarm 告警 + 降级查 DB 取当前余额，DB余额非空时回填缓存(set)。 | PoolBalanceCacheServiceImpl.getPoolBalanceCache / PoolBalanceCacheServiceImpl.getPoolBalanceDB | 高 |
| BR-CACHE-004 | 缓存与DB同步动作（缓存均在DB成功之后）：创建用 set(写缓存失败仅 businessAlarm 不阻断创建)、追加用 incrBy、调拨目标 incrBy/源 decrBy。 | JingbeanServiceImpl.createActivity / JingbeanServiceImpl.appendJingbean / JingbeanServiceImpl.allocatBalance | 高 |

---

## 豆池阈值报警（Alarm）— BR-ALARM

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-ALARM-001 | 定时阈值报警扫描条件（六项同时满足）：BeanAlarm=1(开关开) 且 AlarmStatus=0(可报警) 且 AlarmType 非空 且 AlarmBalance>=Balance 且 BeginDate<=now 且 EndDate>=now；每轮取 20 条，全部处理完则停。 | BusinessAccount.xml balanceAlarm / BusinessAccountAlarmServiceImpl.execute | 高 |
| BR-ALARM-002 | 报警类型路由：1=邮件、2=短信、3=邮件+短信全报警；其他/空不发。 | BusinessAccountAlarmServiceImpl.execute | 高 |
| BR-ALARM-003 | 报警去重：每条报警后置 AlarmStatus=1(已报警)防重复；追加额度时由 BR-BGT-009 重置为0恢复可报警；单条异常包在 for 内不影响后续。 | BusinessAccountAlarmServiceImpl.execute / BusinessAccount.xml balanceAlarmFinished | 高 |
| BR-ALARM-004 | 主动阈值报警仅对状态=进行中(ONGOING)活动生效：按豆池id反查进行中活动，查不到不报警；命中取第一条向申请人+关注人(限20)+管理员发邮件，并向相关人ERP发咚咚提醒。 | ActivityAlarmServiceImpl.beanPoolThresholdAlarm / ActivityAlarmServiceImpl.sendEmail | 高 |

---

## 商业化配置（Commercialization）— BR-CML

> 归属说明：UseRule（使用规则）与 PointInfo（积分类型）JSF alias 为 `commercialization-bmall-local`，服务对象是商业化 bmall，业务语义更接近商业化/mall 配置域；但代码上与豆池管控同库部署、共用基础设施。视为 budget 域内商业化配置子模块；商业化域独立建仓时为优先迁出候选。

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-CML-001 | 使用规则名称唯一：新建前按名称查重，重复拒绝"豌豆名称重复请重新填写"。 | UseRuleDetailServiceImpl.insert | 高 |
| BR-CML-002 | 使用规则变更日志：增删改全程写日志，新建="新建"、启用="启用"、未启用更新="更新"、删除="删除+id+名称+描述"。 | UseRuleDetailServiceImpl.insert / UseRuleDetailServiceImpl.deleteById / UseRuleDetailServiceImpl.updateById | 高 |
| BR-CML-003 | 已启用使用规则编辑受限：oldStatus=1 时只记名称/描述新旧对照日志；删除/更新影响行数必须为1，否则报"the rule is invalid or started"并回滚。 | UseRuleDetailServiceImpl.updateById / UseRuleDetailServiceImpl.deleteById | 高 |
| BR-CML-004 | 积分类型名称唯一：插入主键/唯一冲突 → 抛"积分类型重复"。 | PointInfoServiceImpl.insert | 高 |
| BR-CML-005 | 积分类型"是否支持换Pin"标志：reSetPin=1 支持，空/其他不支持；初始化后不可修改（PointFlagEnum 注释口径，需PM确认是否硬约束执行）。 | PointFlagEnum.isNeedReSetPin | 中 |
| BR-CML-006 | 积分类型状态枚举：1=启用(start)、0=停用(stop)；创建/修改时校验 pointStatus 必须为枚举值否则"pointStatus illegal"，创建额外校验 pointName/operateUser 非空、pointFlagMap key 合法且无null值。 | PointInfoRpcFacadeImpl.create / PointInfoRpcFacadeImpl.updateById | 高 |

---

## 定时任务（Job）— BR-JOB

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JOB-001 | 交易明细清理保留期：定时清理申请日早于 `now+saveDataMonthsLimit个月`(可配负值=保留近N月)的交易明细，按 tranDetail.clean.pageSize 批量分页逐条删除；开关与周期由 clear.tranDetail.quartz.autoStartup/cronExpression 配置。 | TranDetailClearDataServiceImp.execute | 高 |

---

## 配置开关 / 降级（附记，影响多条 BR）

| 开关 | 作用 | 证据（ClassName.method） |
|------|------|------|
| `default.switch` | 默认值回填总开关：开则创建时回填站点/积分类型/租户；查询接口关闭时三者必填（见 BR-BGT-003） | JingbeanServiceImpl.createActivity / queryBusinessAccounts |
| `default.site.id=301` / `default.pointType=0` / `default.tenant.id=1024` | 全渠道融合默认站点/积分类型/租户 | JingbeanServiceImpl（字段默认值） |
| `spring.oms.poolCompareTopic` | 余额比对 MQ Topic（见 BR-BGT-014） | JingbeanServiceImpl.sendPoolCompareMessage |
| `tranDetail.clean.pageSize` / `tranDetail.clean.saveDataMonthsLimit` | 明细清理批量大小/保留月数（见 BR-JOB-001） | TranDetailClearDataServiceImp.execute |
| 缓存写降级 | 创建豆池写缓存失败 → businessAlarm 告警但不阻断创建（DB已成功）；set 内置失败重试一次 | JingbeanServiceImpl.createActivity / JingbeanServiceImpl.setJimdb |
