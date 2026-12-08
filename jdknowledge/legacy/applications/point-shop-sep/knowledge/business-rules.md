# point-shop-sep 业务规则（权威正文）

> 本文件为 BR 权威副本。domains/finance 只保留注册表/索引指向此处。
> 来源：源码逐类核实（~/jd-repos/point-shop-sep），2026-06-29 全量重写。锚点为 ClassName.method（不写行号，行号易腐）。
> BR 前缀 `BR-PSS-`（PSS=Point-Shop-Sep/积分商城），与兄弟应用 jd-sep（BR-SEP-）隔离。
> **京豆关系定性**：本仓是京豆下游消费方。BR-PSS-11~23/31（京豆调用契约相关）可作"京豆对外契约的消费侧佐证"，京豆 SoT 在 jifen-soa/marketingbeans，不混入京豆 Core。

## 归属说明
- **通兑编排（exchange）**：BR-PSS-01~10 → 本仓核心（事业群↔集团积分兑换的校验/扣加顺序/回滚/状态机/风控/防重）。
- **京豆调用契约（jingbean_contract）**：BR-PSS-11~23、31 → 防腐层对京豆中台的调用契约（幂等/sn/操作类型/回滚语义/多租户路由/建池权限）。
- **积分池/事业群（scorepool_partner）**：BR-PSS-24~26。**本地流水（local_flow）**：BR-PSS-27。**冻结查询（frozen）**：BR-PSS-28~29。**外部登录态（outuser）**：BR-PSS-30。**老版 HTTP（legacy_http）**：BR-PSS-32~33。**多渠道路由（supplier_route）**：BR-PSS-34~35。

---

## 积分通兑编排（Exchange）— 本仓核心

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-PSS-01 | **通兑前置三连校验**：先取事业群信息→事业群积分通道→集团积分通道，任一为空即抛"无XX信息"业务异常终止 | ScoreExchangeServiceImpl.getBusinessPartnerBo / getPartnerScoreChannelBo / getGroupScoreChannelBo | 高 |
| BR-PSS-02 | **通兑余额校验**：查 C 用户在事业群渠道积分，结果为空或不成功抛"积分查询失败"；可用余额 < 申请兑换分值抛"积分不足"（错误码均 707 FAIL_SCORE_EXCHANGE，非 700） | ScoreExchangeServiceImpl.verifyUserPartnerScore | 高 |
| BR-PSS-03 | **通兑汇率换算必须整除**：汇率格式"a:b"，集团积分=事业群积分×(b/a)（用 Fraction 精确计算），结果非整数直接抛"未整除"异常，**不做舍入** | ScoreExchangeManagerImpl.computeScoreRate | 高 |
| BR-PSS-04 | **通兑扣加顺序固定**：先扣事业群积分（deductPartnerScore），成功后再给集团加积分（addChannelScore）；任一调用结果为空或失败抛 FAIL_SCORE_EXCHANGE；加积分失败前先触发事业群回滚 | ScoreExchangeManagerImpl.exchangeOperate(private) | 高 |
| BR-PSS-05 | **集团加积分失败→回滚事业群扣减**：调 addPartnerScore 把扣掉的回加；回滚结果为空 **或 data≥1** 视为回滚失败，抛 ROLLBACK_FAIL_SCORE_EXCHANGE(708)（data<1 才算回滚成功） | ScoreExchangeManagerImpl.rollPartnerExchangeScore | 高 |
| BR-PSS-06 | **通兑单状态随结果流转**：均成功→PRODUCE_SUCCESS(2)；通兑业务异常(707)→PRODUCE_FAILED(3)；回滚失败(708)→FAIL_ROLLBACK(5,"事业群已扣减,集团未加入")；其余异常不改状态直接上抛。三终态均人工不可逆 | ScoreExchangeManagerImpl.exchangeOperate / ScoreExchangeStatusEnum | 高 |
| BR-PSS-07 | **风控五态分流**：NORMAL(0)/WHITE(-1)→正常执行通兑；SUSPECTED(1)→存疑似单(状态0)延迟1天异步处理；RISK(2)或风控为null→存风险单(状态-1)不执行；风控接口失败抛 707 | ScoreExchangeServiceImpl.exchangeOperate / exchangeOperateRisk | 高 |
| BR-PSS-08 | **疑似单延迟到账**：疑似单保存时 delayOrderDate=创建时间+1天；定时任务按 party_b_business_type 捞取 yn=1 且 **created_order_date≤now**（注：捞取用创建时间过滤，delayOrderDate 仅落库不参与捞取筛选）且状态=SUSPECTED_RISK_ORDER 的延迟单补兑（定时任务非 MQ） | ScoreExchangeManagerImpl.saveScoreExchange / ScoreExchangeServiceImpl.exchangeOperateAsync | 高 |
| BR-PSS-09 | **通兑入口 UUID 防重**：exchangeOperate 前按 uuid 查通兑单，已存在则抛"UUID重复"（注释明确 TODO 待加唯一索引，当前为查询防重非 DB 约束，存在并发窗口） | ScoreExchangeProviderServiceImpl.exchangeOperate | 高 |
| BR-PSS-10 | **通兑分值合法性**：uuid/partnerBusinessType/userPhone/userPin/score 任一为空即拦截；score≤0 抛"积分数值非法"(707) | ScoreExchangeProviderServiceImpl.exchangeOperate | 高 |

---

## 京豆调用契约 / 适配防腐层（Jingbean Contract）— 京豆消费侧佐证

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-PSS-11 | **京豆增减幂等**：调京豆增/减后，结果码为成功 或 REPEAT(重复交易) 均视为成功；结果为空抛 JSF_ERROR，其余非成功码抛参数异常 | PointsScoreSupplier.operateScore | 高 |
| BR-PSS-12 | **京豆交易流水号(sn)=业务 uuid**：增减请求 sn=param.uuid（唯一标识，长度<50），由京豆侧据 sn 去重；金额=operateScore | PointsScoreSupplier.buildOperateJPeasRequest | 高 |
| BR-PSS-13 | **京豆操作类型二元**：operateType 仅 1-积分扣减(consumeBeans) / 2-积分发放(incomeBeans)，由 ScoreOperateTypeEnum 校验，非法即拦截 | PointsScoreSupplier.operateScore / ScoreOperateTypeEnum | 高 |
| BR-PSS-14 | **部分回滚仅限白名单租户**：仅 businessGroup ∈ partScore.businessGroup（配置默认=2008，小理ERP自研购物送积分场景）走"部分退积分"分支，其余走京豆 rollbackeBeans 全量回滚 | PointsScoreSupplier.rollBackScore / isPartScoreBusinessGroup | 高 |
| BR-PSS-15 | **全量回滚金额=oldScore**：全量回滚 jPeasRequest.amount=param.oldScore（原交易分值），sn=param.uuid，调京豆 rollbackeBeans；返回成功/REPEAT 才算成功，否则抛 SCORE_ROLLBACK_FAIL | PointsScoreSupplier.rollBackScore / buildRollBackJPeasRequest | 高 |
| BR-PSS-16 | **增加类部分回滚=反向扣减扣至零为止**：先按 oldScore 调 incomeBeans 匹配原新增→查余额→余额>0 则扣 min(余额,operateScore)，余额≤0 不再扣；匹配新增非成功/非REPEAT 抛"匹配原新增记录失败" | PointsScoreSupplier.incomeRollBackScore | 高 |
| BR-PSS-17 | **扣减类部分回滚=反向新增**：先按 oldScore 调 consumeBeans 匹配原扣减→成功后用 sn="add"+rollBackUuid、amount=operateScore 调 incomeBeans 反向新增；匹配扣减失败抛"匹配原扣减记录失败" | PointsScoreSupplier.consumeRollBackScore | 高 |
| BR-PSS-18 | **回滚匹配失败即终止**：部分回滚两分支均先匹配原记录，返回非成功/非REPEAT 抛"匹配原新增/扣减记录失败"，不继续 | PointsScoreSupplier.incomeRollBackScore / consumeRollBackScore | 高 |
| BR-PSS-19 | **京豆过期不存在码特殊处理**：查过期积分码=0050(NOT_EXIST) 返回 expireBeans=0；SUCCESS 正常解析；其余非成功码内部抛参数异常，但整方法被 try/catch 兜住——异常仅记日志不外抛，最终返回 null（非成功码=静默降级返 null，非业务异常上抛） | PointsScoreSupplier.queryUserExpireScore | 高 |
| BR-PSS-20 | **京豆备注默认"兑鸥"仅限前台展示位**：增减/回滚请求 userVisibleInfo.zh_CN 为空时默认填"兑鸥"，但 memo 字段直接用 operateRemark（不默认，可为空）。两字段不一致是设计如此 | PointsScoreSupplier.buildOperateJPeasRequest / buildRollBackJPeasRequest | 高 |
| BR-PSS-21 | **京豆请求签名**：signature=MD5(callerId_businessId_pin_key)，接口防伪 | PointsScoreSupplier.initJPeasRequest | 高 |
| BR-PSS-22 | **京豆 Facade 多租户路由**：beanName=匹配组名+"JingBeanJsfFacade"。兑鸥按 pointsType+site+businessGroup 匹配：1条用其组名，0条回落默认 DUIOU 组，>1条抛配置错误；商业化按 pointsType+site+tenantId：必须恰好1条，否则(0或>1)抛配置错误 | PointsBeanFactory.buildJingBeanJsfFacade / getGroupName | 高 |
| BR-PSS-23 | **仅兑鸥支持建积分池**：建池前置判 isDuiou(pointsType=duiouPointsType 且 site=duiouSite 且 businessGroup≠cjgBusinessGroup)，否则抛"only duiou support"。三阈值来自 DUCC 配置（默认 10000/339/2012），非硬编码 | PointsBeanFactory.buildActivityRuleJsfFacade / isDuiou / PointsConfig | 高 |
| BR-PSS-31 | **京豆建池发放上限不限**：积分池 issueTotal 固定 Long.MAX_VALUE（不设发放总量上限）；其余权限/阈值/风控级别/营销标识/部门 全从 JingBeanProperties 配置注入 | PointsScoreSupplier.buildActivityRequest / JingBeanProperties | 高 |

---

## 多渠道积分路由（Supplier Route）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-PSS-34 | **五种积分提供方按名+类双匹配路由**：HTTP/JSF/POINTS(京豆)/CRM/WANJIA，按 supplierName+supplierParam 类型联合匹配，不匹配抛"name and param class not match"；命中后取对应 Spring bean 执行 | ScoreSupplierServiceImpl.getScoreSupplier / ScoreSupplierEnum.enumOf | 高 |
| BR-PSS-35 | **新版操作入参强校验**：operateScore 校验 uuid/operateScore/operateRemark/operateType 非空且 operateType 必在枚举内（不走 checkScoreBasicsInfoParamDto）；rollBack 额外校验 rollBackUuid/oldScore 非空且先走 checkScoreBasicsInfoParamDto；查询/扣加回滚校验 supplierName/businessGroup/businessType/supplierParam 非空；**建池仅校验 businessType 非空**（不校验 supplierName/supplierParam） | ScoreSupplierServiceImpl.operateScore / rollBackScore / createScorePool / checkScoreBasicsInfoParamDto | 高 |

---

## 积分池 / 事业群管理（ScorePool & Partner）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-PSS-24 | **积分池/事业群唯一**：建池先查事业群存在(无→非法入参)，再查该事业群是否已有积分池，已有抛 DB_DATA_REPEAT；一个事业群只能一个池 | ScorePoolManagerImpl.addScorePool | 高 |
| BR-PSS-25 | **事业群关键字段不可变**：修改事业群时 partnerBusinessType 与原值不一致即抛"partnerBusinessType不能变动"；并先删旧附件再加新附件 | BusinessPartnerManagerImpl.updateBusinessPartner | 高 |
| BR-PSS-26 | **积分池操作全留痕**：新增→OPERATE_SCORE_ADD；修改时存量>0→OPERATE_SCORE_SURPLUS、否则有汇率→OPERATE_SCORE_RATE、其余→OPERATE_SCORE_OTHER，均落 ScorePoolOperate（旧值→新值文案，成败带 JSON） | ScorePoolManagerImpl.addScorePool / updateScorePool | 高 |
| BR-PSS-36 | **积分池充值存量累加**：充值前查积分池存在(无→DB_DATA_NO_EXIST)；写充值流水 scoreSurplus=池现存量+本次充值额，成功后回写池存量(rechargeScore 累加)并落充值流水台账(可带附件) | ScorePoolRechargeManagerImpl.addScorePoolRecharge | 高 |

---

## 本地通兑流水台账（Local Flow）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-PSS-27 | **通兑成功记本地流水**：通兑成功后写 UserScoreFlow，operateType=兑入(1)、rfType=通兑单、记事业群分值(partyB)/集团分值(partyA)/汇率；写入失败抛 707 | ScoreExchangeManagerImpl.addUserScoreFlow | 高 |

---

## 京豆冻结查询适配（Frozen）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-PSS-28 | **冻结查询成功码固定 0000**：冻结余额/流水查询结果非 0000 即抛参数异常；余额 data 或 balance 为空返回 0 | JpointsFrozenSupplier.queryUserFrozenBalance / isSuccess | 高 |
| BR-PSS-29 | **冻结流水分页上限 20**：pageSize 直接透传，中台限制最大 20（仅代码注释，本仓无强校验） | JpointsFrozenSupplier.queryTransactionDetailList | 中 |

---

## 外部用户登录态适配（OutUser）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-PSS-30 | **外部用户登录态必填校验**：supplier/sessionShop/sessionUser 任一为空抛"必要参数为空"，按 supplier 取对应 LoginSupplier bean 校验；店铺权限校验则需 userPin/outBusinessId/outGroupCode 非空，取 AuthSupplier bean | OutUserStatusRpcServiceImpl.queryUserStatus / checkUserShopAuth | 高 |

---

## 老版普通豆 HTTP 适配（Legacy HTTP，@Deprecated）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-PSS-32 | **老版 HTTP 京豆适配防伪**：/api/jingbean/score/* 校验请求 appId+token 与配置一致，否则抛"适配接口认证错误"（仅普通豆，domain=cjg） | ScoreOperateController.checkRequest | 高 |
| BR-PSS-33 | **京豆 SN 自生成(老版)**：sn=pin_时间戳（与新版用业务 uuid 不同，无业务幂等保障；userVisible=1 用户可见，固定 orgId=6），已@Deprecated | JingBeanAdapterImpl.buildJPeasRequest | 高 |
