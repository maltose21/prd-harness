# jbeanAccount 业务规则（权威正文）

> 本文件为 BR 权威副本。domains/finance 只保留注册表/索引指向此处。
> 来源：代码实证（真源 ~/jd-repos/jbeanAccount，codegraph 已索引）。锚点为 ClassName.method（不写行号，行号会随代码漂移）。
> BR ID 前缀 `BR-JBA-`（jbeanAccount 专属）。全文以业务语言为主，类名/方法仅作内部交叉验证。

## 归属说明

- 本仓为「收支明细统计 + 普通豆年度过期」引擎，**只处理普通豆**（营销豆在月度统计中被显式剔除，BR-JBA-01）。
- 京豆余额/发放/营销豆台账不在本仓（JPOS/jifen-soa/marketingbeans）；本仓持有的 SoT 为收支汇总（HBase）与过期任务台账（MySQL）。
- 财务交易明细库为外部只读依赖，本仓仅持有其分库分表路由策略（BR-JBA-26~28）。

---

## 月度收支实时统计（MQ 驱动）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------|------|--------|
| BR-JBA-01 | 月度收支统计**只统计普通豆**：累加时从交易额中剔除营销豆——营销豆额为空则全额计入，否则计入（交易额−营销豆额） | JingBeanMonthMqListener.onMessage | 高 |
| BR-JBA-02 | 月度收支消息**幂等仅判重不阻断**：按「pin_交易码」计数（缓存1天），>1 记 info 重复日志、>10 记 error 日志；**判重命中仍照常累加**（不去重不丢弃，重复消息会被重复计入） | JingBeanMonthMqListener.onMessage / buildRepeatKey | 高 |
| BR-JBA-03 | 月度收支**按符号分桶**：交易额>0 计入「年月_pin_income」，否则计入「年月_pin_expend」；缓存63天 | JingBeanMonthMqListener.buildKey | 高 |
| BR-JBA-04 | **消息无效直接丢弃**：消息体反序列化为空、交易码为空、金额为空或金额==0，跳过不处理（continue） | JingBeanMonthMqListener.onMessage | 高 |

## 年度收支统计（定时批处理）

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-32 | 年度收支统计的 **pin 归属校验**：按 ruleNum（默认24）×200 取模算 dbIndex，仅命中本库 pin 才统计，避免多库扫描重复计数 | YearJingbeanImpl.inDb | 高 |
| BR-JBA-33 | 年度收支定时主链路 update() 直接全年重算并覆盖（year_{年}_{pin}，无 +1 校验）。含 +1 连续性校验（已统计月+1==本月才累加、相等记重复、否则记缺失）的 updateHbase/updateJimdb 为**死代码**，全仓无任何调用方（手动工具 ExpireJpeasToolAction 另写独立方法直接覆盖，不走这两个方法）；故连续性校验当前**不在任何活路径生效** | YearJingbeanImpl.update（updateHbase/updateJimdb 为未调用死代码） | 高 |

## 当年应过期京豆数量计算（双维度）

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-09 | 过期数（**HBase 维度**）= 去年余额（lyb_）+ 当年到截止月逐月支出之和（支出存为负值，故结果即净额） | JposExpireCalculateServiceByAccountImpl.queryExprieJposHbase | 高 |
| BR-JBA-10 | 去年余额 HBase key 主前缀「lyb_{去年}_{pin}」由定时 Job LastYearBalanceImpl 写入；旧前缀 lastYearBalance{pin} 仅存于已弃用手动入口 ExpireJpeasStep1Action（@Deprecated）与工具 Action ExpireJpeasToolAction；旧 key 读取行已在 queryExprieJposHbase / Step4Action 注释废弃，活跃读侧现只认 lyb_{去年}_{pin} 前缀 | LastYearBalanceImpl.save / ExpireJpeasStep1Action（@Deprecated） | 高 |
| BR-JBA-21 | **过期所属年份判定**：当前为1月视为跑「前年」数据（year−2余额+year−1支出），其他月跑「当年」数据（year−1余额+当年到截止月支出） | JposExpireCalculateServiceByAccountImpl.queryExprieJposMysql / ExpireJpeasStep4Action.caculateTime | 高 |
| BR-JBA-24 | 过期数（**财务 MySQL 维度，新算法**）逐笔**去重**：按「pin+交易码+交易时间」三键比较去重（TreeSet），合并当前库+结转库(+特殊结转)三源后再算，避免结转库重复计数 | JposExpireCalculateServiceByAccountImpl.removeDuplicateCase / calcTotalExpiredPeas | 高 |
| BR-JBA-25 | **MySQL 维度过期判定**：交易时间晚于截止日的跳过；早于「当年第一秒」的全额计入（含收入/支出净额）；当年内的只计入支出（负值）；结果为负归零 | JposExpireCalculateServiceByAccountImpl.calcExpiredPeas / getFirstSecond | 高 |

## 五步过期流水线（核验 / 落地 / 状态门控）

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-17 | **双维度交叉核验**（默认 compareType=3）：HBase 与财务 MySQL 算出的过期数相等才更新；不等则用「特殊结转双库查询」二次比对；仍不等标记误差 GAP(4)。compareType=1 只信 MySQL、=2 只信 HBase | ExpireJpeasStep4Action.SingleQueryExpireUserTask | 高 |
| BR-JBA-18 | 核验时最新过期数≤0，标记「无过期京豆」NO_EXPIRE_JPEAS(3) 并把过期数置0（前期有但过期前已用掉） | ExpireJpeasStep4Action.updateExpireAccount | 高 |
| BR-JBA-19 | 落地过期用户**幂等**：按 Jimdb「expire_t{pin}」计数仅首次(==1)落库；过期数>0 才落 type=INIT(0)，缓存默认5天（可配 expireTime） | ExpireJpeasStep2Action.SingleQueryExpireUserTask | 高 |
| BR-JBA-20 | 扣除(Step5)/推送只查 type=INIT(0) 的记录；核验(Step4)入参状态可配（queryType），更新后状态由 updateType 控制；其余终态被自然跳过 | ExpireJpeasStep5Action.caculateExpireUser / ExpireJpeasPushImpl.caculateExpireUser | 高 |

## 过期京豆扣除执行

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-11 | 扣除数量取**过期数与当前余额的较小值**：余额<过期数只扣余额，否则扣过期数 | JposExpireCalculateServiceByAccountImpl.deductExpireJpeas | 高 |
| BR-JBA-12 | 扣豆**幂等键** SN = "jposexpire_{年份}_{pin}"，回滚用同一 SN（每用户每年幂等一次），domain=jpos | JposExpireCalculateServiceByAccountImpl.deductExpireJpeas | 高 |
| BR-JBA-13 | 真实扣除开关 isRealDeduct（配置 jingbean.expire.isRealDeduct）：为 false 时不真调扣豆接口、直接置成功（演练/灰度模式） | JposExpireCalculateServiceByAccountImpl.deductExpireJpeas / spring-config-threadPool.xml | 高 |
| BR-JBA-14 | 扣豆返回「重复扣除(REPEAT)」时落成功表、台账状态记 REPEAT(4)、仍视为成功（flag=true，不重扣） | JposExpireCalculateServiceByAccountImpl.deductExpireJpeas | 高 |
| BR-JBA-15 | 查得余额≤0 时不扣豆，扣除额置0、落成功表（用户已无可扣余额）；若查余额接口本身返回非成功，resultConsume 为空、最终落**失败台账**(message=扣除过期京豆异常，deductNum=0) | JposExpireCalculateServiceByAccountImpl.deductExpireJpeas | 高 |

## 失败重试 / 回滚（逆向）

> CN5 逆向语义辨别：本仓「回滚」= 还原已扣的过期豆（撤销过期扣除，调 JPOS rollbackeBeans，同 SN），属京豆域内逆向操作；不涉及退款退豆（reverseChargeback，在 marketingbeans），也不涉及营销豆按到期日补偿。

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-22 | **回滚已扣过期豆**：调 JPOS 回滚接口、userVisible=0、复用同 SN「jposexpire_{年份}_{pin}」、domain=jpos；仅调接口+记日志，**不写扣除台账**（ROLL_BACK(3) 枚举已定义但无任何写入路径——回滚不留账行） | JposExpireCalculateServiceByAccountImpl.rollbackeDeductExpireJpeas / ExpireJpeasStep5Action.rollbackeDeductExpireJpeas | 高 |
| BR-JBA-23 | **失败自动重试**：从失败台账逐页(最多500页)读记录、用台账中已存过期数重扣；成功则把失败行更新为成功、否则保留失败 | JposExpireCalculateServiceByAccountImpl.failDeductExpireJpeas | 高 |
| BR-JBA-36 | **手动单用户扣除**：实时查 HBase 全年(到12月)过期数，≤0 即放弃，否则按过期数走标准扣除，成功后可回写 SUCCESS(6) | JposExpireCalculateServiceByAccountImpl.manualDeductExpireJpeas / ExpireJpeasStep5Action.manualDeductExpireJpeas | 高 |
| BR-JBA-37 | 仅扣除接口 deductExpireJpeasOnly（重试专用）：成功/重复返回实际扣豆数、失败返回-1，**自身不落任何台账**（落账由 failDeductExpireJpeas 回写） | JposExpireCalculateServiceByAccountImpl.deductExpireJpeasOnly | 高 |
| BR-JBA-40 | 重复用户排查为**仅记日志**：按 Jimdb「expire_find_{pin}」计数（默认3天），>1 仅打 error 日志识别重复，**不更新状态、不阻断扣豆**——非真正去重防护，仅供人工排查 | ExpireJpeasFindDeplicateUserAction.SingleQueryExpireUserTask | 高 |

## 总代用户过期豁免

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-16 | **总代用户豁免**：调用户中心查注册类型 regType==130 即标记总代 GENERAL_AGENT(10)，永不过期、Step5 不扣除 | ExpireJpeasStep3Action.SingleQueryExpireUserTask / UserInfoServiceImpl.getUserPassportInfoVo | 高 |

## 过期 RPC 查询（带降级）

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-29 | **过期 RPC 降级**：DUCC 开关 expireIsStop 打开时按 pin 查直接返回 -1；正常路径累加 HBase 收支后≥0 返回、否则返回0（即降级返回-1，正常底为0） | JposExpireRpcServiceImpl.getPinExpireCount / DuccConfig.isExpireIsStop | 高 |
| BR-JBA-38 | ⚠️ RPC 实时计算分支当前为**调试桩**：组装完真实 key 列表后被 keyList.clear() 清空并替换为硬编码 key「123456_201708_income」，实际不按 pin 查真实过期数（待产研确认本 RPC 是否实际被消费） | JposExpireRpcServiceImpl.getPinExpireCount | 高 |

## 过期京豆推送提醒

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-30 | 过期推送**文案分档**：过期数≥1000 用 more1000 文案，<1000 用 less1000 文案；文案/弹窗内 ### 占位替换为实际过期数 | ExpireJpeasPushImpl.buildMsg | 高 |
| BR-JBA-31 | 过期推送**前置校验**：从 JPOS 过期接口(queryExpireJpos，code=00000)取实时过期数，>0 才推（≤0 跳过）；send=false 为测试模式只打日志不发 MQ | ExpireJpeasPushImpl.pushExpireMsg / SingleQueryExpireUserTask | 高 |

## 风控流水转发

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-05 | 风控转发**先富化再发**：按业务ID查活动，命中则补一/二级部门、活动名、起止时间、活动ID、ERP、一/二级业务类目名等元数据；未命中活动则不富化也不解析调用方 | RiskServiceImpl.sendMQ | 高 |
| BR-JBA-06 | 风控 **POP 调用方名解析**：业务ID=3030（供应商/POP流转池）或二级类目=10118（POP充值）/10128（供应商充值）时，调 POP 接口把操作人转为商家名 | RiskServiceImpl.isPopDomain | 高 |
| BR-JBA-07 | 风控 MQ **发送阈值**：交易额≥20(增收) 或 ≤−100(支出) 才转发，区间内不发；阈值由配置 income/consume 控制（生产 20/−100） | MqServiceImpl.sendRiskMq / mq.properties | 高 |
| BR-JBA-08 | 风控**流水类型标注**：增收=INCOME(1)、支出=CONSUME(2)，随流水发往 risk_messages | MqServiceImpl.sendRiskMq / TransactionEnum | 高 |
| BR-JBA-39 | 风控流水**入口消费**：从风控 MQ 反序列化流水后无条件转 sendMQ 富化转发（不在入口按金额过滤，阈值在 BR-JBA-07 下游判定）；交易码以「_BACK」结尾或可见文案含「京豆换券」的流水仅额外打印日志（不改变转发行为）；反序列化/处理异常抛 RuntimeException 触发 MQ 重试 | RiskMqListener.onMessage | 高 |

## 分库分表路由 / 扩容校验

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-26 | 财务明细**三源合并查询**：当前库+结转库逐页查，特殊结转库仅在 isSpecialQuery 开启时查；三源合并后去重再算过期数 | TransactionDetailServiceImpl / JposExpireCalculateServiceByAccountImpl.calulateByPin | 高 |
| BR-JBA-27 | 分库分表：\|pin.hashCode\| 对（库数×表数）取模定位；当前财务库24库×200表，结转库12库×200表 | spring-datasource.xml / ValidRule24Action | 高 |
| BR-JBA-28 | 结转库路由按 hashCode 正负偏移半数库（正号 +middle=6），越界回退减 middle；特殊结转库再做一次对侧偏移（解决同 pin 两策略撞同一库） | FinancialBackRouterStrategy.router / FinancialBackSpecialRouterStrategy.router | 高 |
| BR-JBA-34 | **12→24库扩容兼容校验**：同 pin 新旧规则下表索引必须相同，且库索引相同或恰差12，否则记 VALID ERROR 告警 | ValidRule24Action.SingleQueryExpireUserTask | 高 |

## 多机任务抢占

| ID | 规则 | 锚点 | 置信度 |
|----|------|------|--------|
| BR-JBA-35 | **多机任务抢占**：多库任务按机器数(IPCount)均分库，每库用 Jimdb 抢占计数(incr==1 者执行)，避免重复跑；年度统计 key EXPIRE_RE_ASSIGN_YEARLY_、推送 key EXPIRE_PUSH_RE_ASSIGN_ | YearJingbeanImpl.reAssign / ExpireJpeasPushImpl.reAssign | 高 |

---

## 置信度说明

- **高**：均经源码 Read/codegraph 确认（计算/扣除/状态机/跨系统调用/阈值/key 模式）。
- 行号已移除，锚点仅记 ClassName.method，避免行号漂移。

## 关联知识

- 状态机定义 → data-model.md（ExpireTypeEnum / ExpireJpeasTaskStatusEnum / compareType）
- 调用链 → api.md（五步流水线 / 月度统计 / 风控转发）
- 配置开关与历史遗留 → common-risks.md
