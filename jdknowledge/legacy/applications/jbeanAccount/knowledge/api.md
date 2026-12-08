# jbeanAccount 接口契约（api）

> 单应用真实接口事实层。来源：docs/training/arch-analysis/11-jbeanAccount.md §3/§7 + spring-config-jsf.xml。
> 本仓**无 JSF 对外发布的交易写入入口**；入口分布为 MQ 消费 / 定时 Job / HTTP 运维 Action。技术名仅作内部验证证据。

## 核心入口（jbeanAccount 侧）

| 入口 | 类型 | 职责 | 关联规则 |
|------|------|------|---------|
| 月度收支统计监听 | JMQ 消费 | 实时累加用户月度收支（只算普通豆） | BR-JBA-01~04 |
| 风控转发监听 | JMQ 消费 | 接收京豆交易流水做风控关联富化转发 | BR-JBA-05~08 |
| 年度收支统计 | 定时 Job | 按月汇总当年收支落 HBase/缓存 | BR-JBA-32/33 |
| 五步过期流水线 Step1~5 | HTTP 运维 Action / Job | 去年余额→落地→总代豁免→双维度核验→扣除 | BR-JBA-17~22 |
| 过期京豆推送 | 定时 Job / 手动 | 查过期数选文案发推送 MQ | BR-JBA-30/31 |
| 过期数查询 RPC | 业务实现（provider 发布待确认） | 按 pin 查当年应过期数，带降级 | BR-JBA-29 |
| 工具类 Action | HTTP 运维 | 手动扣除/回滚/重算/扩容校验等补偿变体 | BR-JBA-22/23/34 |

> 注：过期 RPC 服务（按 pin 查过期数）在代码中为业务实现，但本仓 XML 中未见 jsf:provider 发布配置，可能由上层聚合服务直接依赖或部署侧发布，**provider 归属待确认**。两个 MQ 消费者在 spring-config-mq.xml:87-89 被注释（订阅由部署侧 JMQ 控制台配置），监听器 Bean 由 component-scan 注册。

## 普通豆年度过期主流程调用链（五步流水线）

```
Step1 算去年余额（定时 Job = LastYearBalanceImpl，写 HBase key「lyb_{去年}_{pin}」；spring-config-job.xml:16/25 调度）
  → 已废弃的手动重算入口 ExpireJpeasStep1Action（@Deprecated）仍写旧前缀 lastYearBalance{pin}（与 lyb_ 主链路勿混）[BR-JBA-10]
Step2 落地有过期豆的用户（ExpireJpeasStep2Action）
  → 过期数(HBase维度)=去年余额+当年到截止月逐月支出之和（支出为负=净额）[BR-JBA-09]
  → 按 Jimdb「expire_t{pin}」计数，仅首次(==1)落库 expire_account_N，type=INIT(0)，缓存默认5天 [BR-JBA-19]
Step3 标记总代豁免（ExpireJpeasStep3Action）
  → 调用户中心查 regType==130 → 标记 type=GENERAL_AGENT(10)，永不过期不扣除 [BR-JBA-16]
Step4 双维度交叉核验并更新过期数（ExpireJpeasStep4Action，默认 compareType=3）
  → HBase 维度 与 财务 MySQL 维度 算出的过期数相等才更新；
    不等用「特殊结转双库查询」二次比对；仍不等标记 GAP(4)；最新过期数≤0 标 NO_EXPIRE_JPEAS(3) [BR-JBA-17/18]
Step5 调扣豆接口执行扣除（ExpireJpeasStep5Action → CalculateImpl.deductExpireJpeas）
  → 只处理 type=INIT(0) 的记录 [BR-JBA-20]
  → [JSF] JingBeanJsfFacade.balanceBeans 查余额
  → 扣除数量 = min(过期数, 当前余额)；余额≤0 不扣置成功 [BR-JBA-11/15]
  → isRealDeduct=true 才真调 [JSF] JingBeanJsfFacade.consumeBeans 扣豆；false=演练直接置成功 [BR-JBA-13]
  → SN = "jposexpire_{年份}_{pin}"（幂等键，回滚同 SN）[BR-JBA-12]
  → 返回「重复扣除」→ 落成功表 status=REPEAT(4) 视为成功 [BR-JBA-14]
  → 成功落 expire_jpeas_account_success / 失败落 expire_jpeas_account_fail；回写账户表 SUCCESS(6)/FAIL(5)
```

**过期计算核心入参（业务语言）**：用户标识(pin) + 目标年份 + 截止日期；**出参**：当年应过期普通豆数量、处理状态（初始/无过期/误差/成功/失败/总代）。
**扣除核心入参**：用户标识(pin) + 年份 + 应过期数量 + 是否真实扣除开关；**出参**：实际扣除数量、扣除结果（成功/失败/重复/无可扣）。

## 月度收支统计调用链（MQ 驱动）

```
JPOS 交易系统 → [JMQ] 月度收支统计监听 onMessage
  → 消息无效丢弃（交易码/金额为空或金额=0）[BR-JBA-04]
  → 判重：按「pin_交易码」计数，>1 记重复、>10 记错误（缓存1天）；判重不阻断累加 [BR-JBA-02]
  → 剔营销豆：marketingAmount 为空全额计入，否则计入 amount-marketingAmount [BR-JBA-01]
  → 按符号分桶累加：>0 入「年月_pin_income」，否则入「年月_pin_expend」，缓存63天 [BR-JBA-03]
```

## 风控流水转发调用链（MQ 驱动）

```
JPOS 交易系统 → [JMQ] 风控转发监听（消费 Jingbean_sysmess）
  → 按业务ID查活动，命中则富化：一/二级部门、活动名、起止时间、一/二级业务类目名 [BR-JBA-05]
  → POP 调用方名解析：业务ID=3030 或 二级类目=10118/10128 → [JSF] POP AppService.getAppName 转商家名 [BR-JBA-06]
  → 发送阈值：交易额≥20(增收) 或 ≤-100(支出) 才转发，区间内不发 [BR-JBA-07]
  → 标流水类型：增收=INCOME(1)/支出=CONSUME(2) → [JMQ] 发送至 risk_messages [BR-JBA-08]
```

## 跨系统接口

接收（作为被调方 / 消息驱动，JMQ）：
| 来源 | 我方入口 | 方式 | 场景 | 来源 |
|------|----------|------|------|------|
| JPOS 交易系统 | 月度收支统计监听 | JMQ 消费 | 实时累加用户月度收支 | JingBeanMonthMqListener.java:40 |
| JPOS 交易系统 | 风控转发监听（Jingbean_sysmess） | JMQ 消费 | 接收京豆交易流水做风控关联 | RiskMqListener.java:31 + mq.properties:12 |

发起（作为调用方，JSF / JMQ）：
| 调用方(jbeanAccount) | 被调方 | 方式 | 场景 | 来源 |
|---------------------|--------|------|------|------|
| 过期扣除主流程 | JPOS 京豆台账（balanceBeans/consumeBeans/rollbackeBeans） | JSF | 查余额、执行扣豆、回滚已扣 | jsf.xml:18 + CalculateImpl:1048,1062,1333 |
| 过期推送前置校验 | JPOS 过期服务（queryExpireJpos） | JSF | 推送前查用户实时过期数 | jsf.xml:27 + ExpireJpeasPushImpl.java:209 |
| 总代豁免判定 | 用户中心（getUserIdentificationInfoByPin） | JSF | 判断是否总代用户(regType=130) | jsf.xml:21 + UserInfoServiceImpl.java:41 |
| 风控转发 POP 解析 | POP 商家中心（AppService.getAppName） | JSF | 把 POP 操作人转为商家名 | jsf.xml:24 + RiskServiceImpl.java:78 |
| 风控转发 | 风控系统（risk_messages / riskTopic） | JMQ 生产 | 富化活动元数据后转发 | MqServiceImpl.java:48-50 + mq.properties:15 |
| 过期提醒 | 推送系统（过期推送 Topic） | JMQ 生产 | 过期京豆提醒推送给用户 | ExpireJpeasPushImpl.java:235 + mq.xml:55 |

## 关联知识

- 事件契约（MQ topic/触发/消费方）→ events.md
- 数据模型与状态机 → data-model.md
- 业务规则（权威）→ business-rules.md
