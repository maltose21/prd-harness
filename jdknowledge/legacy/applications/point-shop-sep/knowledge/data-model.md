# point-shop-sep 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：docs/training/arch-analysis/23-point_shop_sep.md §5/§8（带 file:line，含状态机枚举源码核实）。
> **本仓自有库，非京豆库**：京豆账户/明细/过期数据不在本仓，本仓只持有通兑单、本地积分流水台账、积分池/事业群配置。京豆余额/账户/过期数据模型见 marketingbeans/data-model.md（本仓只经 JSF 消费）。

## 核心表（sep-score-market-core，MyBatis，11 个 Mapper）

### ScoreExchange（通兑单，本仓核心 SoT）
| 字段 | 含义 |
|------|------|
| id / uuid | 主键 / 业务幂等号（唯一标识，长度<50，防重） |
| scorePoolId / businessPartnerId | 关联积分池 / 事业群 |
| partyA（集团）businessType/scoreChannelId/score | 集团侧业务类型/积分渠道/分值 |
| partyB（事业群）businessType/scoreChannelId/score | 事业群侧业务类型/积分渠道/分值 |
| scoreRate | 汇率（格式 "a:b"） |
| scoreExchangeStatus | 通兑单状态（见下方状态机） |
| createdOrderDate / finishOrderDate / delayOrderDate | 创建时间 / 完成时间 / 延迟到账时间（疑似单=创建+1天） |
| userPin / userPhone / userName | 用户标识 / 手机号 / 姓名 |

证据：ScoreExchangeManagerImpl.java:275-305

### UserScoreFlow（用户积分流水，本仓本地台账）
| 字段 | 含义 |
|------|------|
| scorePoolId / businessType / partnerBusinessType | 积分池 / 集团业务类型 / 事业群业务类型 |
| operateType | 操作类型（0其他/1兑入/2兑出/3消耗/4回滚） |
| rfId / rfType | 关联单据 ID / 类型（通兑单） |
| scoreRate / partnerScore / score | 汇率 / 事业群分值 / 集团分值 |
| userPin | 用户标识 |

证据：ScoreExchangeManagerImpl.java:319-338；BR-PSS-27

### ScorePool（积分池）
| 字段 | 含义 |
|------|------|
| id / businessPartnerId | 主键 / 关联事业群 |
| businessType / partnerBusinessType | 集团业务类型 / 事业群业务类型 |
| scoreRate / scoreSurplus | 汇率 / 存量 |

证据：ScorePoolManagerImpl.java:59-77；约束：一个事业群只能建一个积分池（BR-PSS-24）

### 其他表
ScorePoolOperate（积分池操作日志）、ScorePoolRecharge（充值记录）、BusinessPartner（事业群）、ScoreChannel（积分渠道）、AttachFile（附件）、Task（任务）、ExchangeMonthBill/ExchangeBillDetail（对账单）。Mapper 清单见 core/resources/mapper/*.xml（11 个）。
ID 生成：SequenceUtil + SequenceKeyEnum（SE_SCORE_EXCHANGE/SE_SCORE_POOL/SE_BUSINESS_PARTNER 等）。[ScoreExchangeServiceImpl.java:103]

---

## 状态机：通兑单 ScoreExchangeStatusEnum

> 源码核实：ScoreExchangeStatusEnum.java:8-16（枚举值/文案逐字核对一致）。

| code | 状态 | 含义 | 进入条件 | 终态 |
|------|------|------|---------|------|
| -1 | RISK_ORDER | 风险订单 | 风控=RISK/null（不执行通兑） | — |
| 0 | SUSPECTED_RISK_ORDER | 疑似风险订单 | 风控=SUSPECTED（延迟 1 天异步重走） | — |
| 1 | WAIT_PRODUCE | 兑换中 | 通兑单初建（saveScoreExchange） | — |
| 2 | PRODUCE_SUCCESS | 兑换成功 | 扣事业群 + 加集团均成功 | ✅ 终态 |
| 3 | PRODUCE_FAILED | 兑换失败 | 通兑过程业务异常 | ✅ 终态 |
| 4 | HAS_CANNEL | 已取消 | 枚举存在，本仓主流程未见写入（疑取消场景预留） | — |
| 5 | FAIL_ROLLBACK | 回滚失败 | 事业群已扣减但集团未加入且回滚失败 | ✅ 终态（需人工介入） |

**流转**：
```
WAIT_PRODUCE(1)
  ├─[扣事业群+加集团均成功]→ PRODUCE_SUCCESS(2)  ✅
  ├─[通兑业务异常]──────────→ PRODUCE_FAILED(3)   ✅
  └─[加集团失败且回滚失败]──→ FAIL_ROLLBACK(5)    ✅ 需人工

风险分支（建单即终态/挂起）：
  风控=RISK/null  → RISK_ORDER(-1)              不执行
  风控=SUSPECTED  → SUSPECTED_RISK_ORDER(0)     延迟1天 → 异步重走主流程
```
证据：ScoreExchangeManagerImpl.java:66-87,166-174；ScoreExchangeServiceImpl.java:110-132；BR-PSS-06/07

---

## 关键枚举

| 枚举 | 取值 | 证据 |
|------|------|------|
| RiskLevelUserEnum（风控等级，消费自 sep-score-api） | NORMAL(0)/WHITE(-1)→执行；SUSPECTED(1)→延迟；RISK(2)/null→拒绝 | ScoreExchangeServiceImpl.java:115-132 |
| ScoreOperateTypeEnum（新版操作类型） | 1-积分扣减(consumeBeans) / 2-积分发放(incomeBeans) | api/enums/ScoreOperateTypeEnum.java:10-12（PointsScoreSupplier:13 import 此副本；api/score/enums/ 另有未引用同名副本） |
| ScoreSupplierEnum（积分提供方，5 种） | HTTP / JSF / **POINTS(积分中台/京豆)** / CRM / WANJIA | ScoreSupplierEnum.java:14-19 |
| ScoreChannelTypeEnum（旧版渠道类型） | 1-HTTP / 2-JSF / 3-积分中台 | ScoreChannelTypeEnum.java:4-17 |
| UserScoreFlowOperateTypeEnum（流水操作类型） | 0其他/1兑入/2兑出/3消耗/4回滚 | UserScoreFlowOperateTypeEnum.java:11-15 |
| ScorePoolOperateTypeEnum（池操作类型） | 0其他/1调汇率/2调存量/3新增 | ScorePoolOperateTypeEnum.java:11-14 |
| BusinessResultCode（结果码） | 707-通兑失败 / 708-通兑回滚失败 | BusinessResultCode.java:18-19 |

---

## 配置开关 / 降级（运行时）

| 开关/配置 | 作用 | 证据 |
|------|------|------|
| `partScore.businessGroup`(=2008) | 部分回滚白名单租户组（消费返利退单部分扣回），不在名单走京豆全量回滚 | PointsScoreSupplier.java:76-87 + application.properties:52；BR-PSS-14 |
| `sep.points.config`（DUCC，热更新） | 京豆多租户分组路由表（兑鸥组 duiouGroups / 商业化组 commercializationGroups），运行时 onPropertyChange 动态刷新 | DuccConfig.java:27-53 + PointsBeanFactory.java:81-117；BR-PSS-22 |
| `jingBean.isMarketing` | 京豆建池豆种开关：1=营销豆池 /（0,null）=普通豆 | JingBeanProperties.java:85-87 |
| `jingBean.permission` | 京豆操作权限位：1增/2扣/3查余/4查明细/5强扣/6回滚/8bill查询 | JingBeanProperties.java:45-47 |
| `jingBean.poolManage` | 豆池是否无界（1有界） | JingBeanProperties.java:89-91 |
| `jingBean.issueThresholdNumber`/`thresholdNum`/`riskLevel` | 单笔发放阈值(0不限)/发放预警值(0不判)/风控级别(31白名单) | JingBeanProperties.java:49-59；BR-PSS-31 |

> 京豆建池发放上限固定 Long.MAX_VALUE（不设发放总量上限），其余阈值/风控级别来自 JingBeanProperties 配置。[PointsScoreSupplier.java:533,539-550；BR-PSS-31]

---

## 京豆数据（本仓只消费，不持有）

京豆余额/明细/过期/分桶**不在本仓**，均经 JSF 实时查京豆中台：
- 余额 ← balanceBeans；明细 ← detailBeans；过期 ← queryUserBeanExpireDetail（余额不存在码 0050 返回 0 不报错，BR-PSS-19）；冻结 ← jpoints-frozen 冻结中台（成功码固定 0000，BR-PSS-28）。
- 京豆账户/分桶/过期数据模型 → 见 marketingbeans/data-model.md（SoT 所在）。
