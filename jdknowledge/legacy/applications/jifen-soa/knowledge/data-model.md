# jifen-soa 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：core/activity.md（活动规则字段/枚举/积分池）+ core/income.md（交易号/风控级别映射）+ core/consume.md（逆向语义/拆分路径）。
> 注：营销豆/普通豆物理表结构（UserAccounts/marketing_bean/marketing_bean_detail/TransactionDetail）全部归 marketingbeans/data-model.md（按矩阵 core/balance.md → marketingbeans）。本文件覆盖 jifen-soa 编排层的配置模型与状态机。

## 活动规则模型（ActivityRule）

活动规则是京豆发放/消费的核心配置，**通过 jingBeanId 关联**（方法名 getActivityRuleByBusinessId 传入的实为 jingBeanId，活动规则无独立 businessId 字段）。[BR-ACT-001]

关键字段：
| 字段 | 含义 |
|------|------|
| activity | 状态/有效期 |
| jingBean | callerId/topBusinessId/secondBusinessId/key/jingBeanId |
| isMarketing | 营销豆标识 |
| issueThresholdNumber | 发放上限（=0 表示不限制） |
| minJingBeanNums | 最小发放量 |
| marketingEffectiveDays | 营销豆有效天数 |
| riskLevel | 风控级别 |
| site | 站点 |
| relationBeanPoolId / Key | 关联豆池 |
| activityPurpose | 拉新/促活 |
| businessType | 业务类型 |
| limitOverSeasRegistered | 海外注册限制开关 |
| permissions | 接口权限 |

**活动状态机**：状态值含 ONGOING（进行中，发放/消费/兑换的前置必要条件）等；有效期窗口校验。活动规则两级缓存（Guava 本地 TTL 2 分钟 + Redis TTL 24 小时），创建/修改/状态变更/京豆信息变更/关联豆池变更均触发写 Redis；降级开关 activityRuleCacheIsStop。[BR-ACT-002]

## 交易号模型（transactionCode）

- 结构：`transactionCode = callerId_businessId_sn`，SN 由调用方传入。
- 唯一性：同一 callerId+businessId+sn 全局唯一防重。[BR-INC-005]

## 风控级别映射（活动 riskLevel，发放侧）

| riskLevel | 映射阈值 | 说明 |
|-----------|---------|------|
| 6 或 null | — | 不调风控平台直接放行 |
| 1/2/3 | 0d（最严） | 三级映射同一阈值 |
| 4 | 1d | |
| 5 | 5d | |

全局开关 riskIsStop（开则整体跳过放行）；仅在 riskIsStop=false 且 level∈[1,5] 时比对用户风险分（超阈值拒绝）。[BR-INC-001]

## 用户属性类型枚举（EBeanCopywriterType，约 20 值）

文案个性化用户属性类型（BR-ACT-007）。实际 20 个值，含：
| 类型 | 判断方式 |
|------|---------|
| 过期京豆用户（4 档） | 0-1天/1-3天/3-7天/7-30天内过期京豆数量（已内置"余额不为0"前提；EXPIR_USER_7_30 调年底到期专用接口） |
| 未领取返豆用户 | 购物返豆手动领取服务查询未领取记录 |
| 账户变动用户（3 档） | 昨日入账/昨日支出/PLUS十倍返京豆 |
| 首购用户 | 用户营销标签 first_purchase |
| 广义新用户 | 首购标签有效 或 270 天内有购买行为 |
| 老用户 | 首购无效 且 270 天内无购买行为 |
| 全量用户 | 兜底，直接命中 |

余额维度（为0/不为0）作为过滤条件参与匹配（互斥剔除逻辑 getNewListByType）；部分类型已把余额烘焙进枚举值本身（非干净笛卡尔积）。实际生效规则条数由运营库表配置，非固定 18。文案缓存 Guava TTL 30 秒/Redis 2 分钟。

## 积分池（JfPool）模型

- 概念：京豆发放的预算管理单元，活动发放从积分池扣减额度。是按业务来源隔离的京豆子账户，不同池过期规则可能不同。[core/global.md, core/activity.md]
- 与活动规则关联：活动规则表记录关联豆池 ID、密钥、预警阈值。
- 操作：创建/编辑/追加额度/转移额度/查询流水，均通过扩展点校验后执行。
- 豆池类型：有界豆池（PoolManage=1 且 ForceBalance=1）触发超发校验；isMarketingPool 区分营销豆/普通豆豆池。[BR-INC-006/007]
- 积分池扩展点（7 个独立）：Create/Edit/Update/Append/Transfer/Detail/DetailOps（Edit≠Update、Detail≠DetailOps）。[BR-ACT-001 扩展点架构]

## 扩展点清单（25 个，Activity 架构）

| 分类 | 扩展点 | 说明 |
|------|--------|------|
| 核心校验（7个） | IncomeJfCheckExt | 发积分校验 |
| | ConsumeJfCheckExt | 扣积分校验 |
| | EnforceConsumeJfCheckExt | 强制扣积分校验 |
| | BalanceJfCheckExt | 查余额校验 |
| | DetailJfCheckExt | 查明细校验 |
| | ExpireJfCheckExt | 查过期校验 |
| | RollbackJfCheckExt | 回滚校验 |
| 发放增强（2个） | IncomeJfRiskExt | 发积分风控 |
| | IncomeJfVerifyUserGroupExt | 发积分用户群体校验（如海外注册限制） |
| JSF 转发（7个） | ForwardJsf*Ext | 将请求转发到独立积分服务（华冠使用） |
| 积分池（7个） | *JfPoolCheckExt | Create/Edit/Update/Append/Transfer/Detail/DetailOps |
| 通知（2个） | GetNoticePushMessageExt | Push 消息内容 |
| | GetNoticeSMSExt | 短信内容 |

## 消费分摊/拆分状态（编排逻辑，BR-CSM-008/017）

- **默认计算路径**（无 consumeDetailRequest）走 consumeCalc：默认 3 层 = 当年营销豆 → 明年营销豆 → 普通豆；仅当「年底过期停止开关为关 且 交易日命中年底特定日期列表」时，在"明年营销豆"前插入"年底将过期普通豆"层（数量取 queryCommonPointsExpire 与普通豆余额较小值）。门控 ConsumeCalcServiceImpl:42。
- **调用方指定拆分路径**（含 consumeDetailRequest）走 splitMarketAmount：只拆 2 层（当年营销豆→明年营销豆），普通豆数由入参 generalAmount 指定。
- 注：分摊"计算"逻辑由 marketingbeans ConsumeCalcService 实际承担；jifen-soa 经 General/Domain 编排触发。

## 三条逆向语义（CN5，编排视角）

| 语义 | 触发 | 编排入口 | 调用方 |
|------|------|---------|--------|
| 回滚 Rollback | 结算卡单撤销消费 | RollbackJfDomainService.check → marketingbeans 回滚 | 结算中台 |
| 逆向退豆 reverseChargeback | 退款退货 | JingBeanGeneralService → marketingbeans ChargeBackService（异步 worker 逐笔新发） | 聚宝盆（退款系统） |
| 过期 Expire | 超有效期 | ExpireJfDomainService.check / jifen-soa-job 编排 → marketingbeans 过期 | 定时任务 |

> 行为细节（流水/对冲/有效期继承）落账在 marketingbeans，见 marketingbeans/business-rules.md 与 data-model.md。
