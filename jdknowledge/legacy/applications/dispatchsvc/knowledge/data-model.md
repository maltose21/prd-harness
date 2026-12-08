# dispatchsvc 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：arch-analysis §5/§8 + 源码确认。
> ⚠️ 本仓**只直管 activity_rule 一张表**（活动规则元数据，但业务属主在活动域）；京采豆源库(jcb)只读、积分中台目标库(jingbean)写入，二者为**表外仓**，schema 真相以各自属主仓为准。

## 本仓直管表

### activity_rule（活动规则表，本仓 MyBatis 直管）

来源：ActivityRuleMapper.xml:4-36（resultMap 全字段）

| 字段 | 含义 | 备注 |
|------|------|------|
| id | 主键 | 全表巡检按 id 倒序分段扫描 |
| activity_status | 活动状态 | 预警 Job 仅扫"进行中(1)"；状态流转 Job 据此推进 |
| start_date / end_date | 活动起止时间 | 状态流转判定依据（到点推进） |
| issue_threshold_number | **发放阈值数量** | 预警依据，随规则透传给下游台账判阈值 |
| risk_level | 风险等级 | 透传 |
| site | 站点 | 预警/状态流转默认只处理 7鲜（BU.JD_7FRESH） |
| caller_id / business_id / top_business_id / second_business_id | 调用方/业务分类 ID | 透传 |
| points_type | 积分种类 | 京采豆=7 |
| tenant_id / app_id / app_business_id / key / permission / unique_id / extend_value | 租户/应用/权限等元数据 | 透传 |

> activity_rule 业务属主在活动域；本仓只做：①预警扫描（只读 queryOnGoingActivity）；②状态流转（SQL 算目标状态后委托 jpos 落库，本仓不直接 UPDATE 状态）。

## 表外仓（只读源 / 写入目标）

### 京采豆源表（jcb 库，只读，DataCompareTask.java:33-34）

| 表 | 内容 | 关键字段 |
|----|------|---------|
| b2b_rebate_cat_brand_aggregate | 账户类目品牌聚合 | bean_amount（余额）、router=pin、version |
| b2b_rebate_detail_flow | 收支流水明细 | — |
| b2b_rebate_operate | 操作记录 | operate_type |
| b2b_rebate_afs_info / b2b_rebate_afs_cal | 售后单与售后计算 | return_state、return_amount、bean_type |
| b2b_rebate_bean_ext | 用户扩展 | freeze、last_use_time |

### 积分中台目标表（jingbean 库，写入，DBTableMapperConfig.java）

| 表 | 内容 | 唯一键 | 关键字段 |
|----|------|--------|---------|
| useraccounts_NNNN | 账户 | account_no + pin | Balance(分)、account_no、version、points_type=7 |
| transactiondetail_NNNN | 交易明细 | TransactionCode + account_no + pin | Amount(分)、trans_type、back_amount、origin_trans_code、after_balance |
| user_info_NNNN + ES user_info 索引 | 用户信息 | — | — |

分库分表路由：库索引与表索引均由 |hash(pin 小写)| 对 200（表）/库表总数取模决定；表名后缀 _0001~_0200。[BR-DSP-032; DataSourceConfig.java:22-31; DBTableMapperConfig.java:431-447]

## 状态机/枚举

### 活动状态 ActivityStatus（ActivityStatus.java:9-54）

| 值 | 含义 | 说明 |
|----|------|------|
| 0 | 未进行 CREATED | start_date<now 时由状态流转 Job 推进到 1 |
| 1 | 进行中 ONGOING | **预警 Job 仅扫此状态**；end_date<now 时推进到 -1 |
| 1 | 进行中(已过期) ONGOING_OUTOFDATE | **与 ONGOING 同值(1)**，SQL 按 value=1 一并命中（预警/流转 SQL 用 @ONGOING.value=1，故此常量与 ONGOING 行为等同）[ActivityStatus.java:15] |
| -1 | 已结束 FINISHED | 终态 |
| -2 | 未进行(停止) STOPED | 终态（人工停止），状态流转 Job WHERE 不覆盖此值 |

> ⚠️ 枚举共 **5 个常量**，但只有 4 个不同 value：ONGOING(1) 与 ONGOING_OUTOFDATE(1) 共用 value=1，按值匹配的 SQL 会同时命中两者。
流转：CREATED(0) --start_date 到--> ONGOING(1) --end_date 到--> FINISHED(-1)。[ActivityRuleMapper.xml:73-85]
> 终态：FINISHED(-1)、STOPED(-2)。STOPED 不被状态流转 Job 覆盖（人工停止后不再自动流转）。
> 注：jpos 中间件侧另有同名 ActivityStatus 枚举（com.jd.jpos.jingbean.rpc.en.ActivityStatus，ActivityRuleStatusTask.java:13,89 引用），本仓委托落库时用其值。

### 京采豆操作类型 BeanOperateTypeEnum（BeanOperateTypeEnum.java:7-19）

0 收入 / 1 预占 / 2 拆单 / 3 返还预占 / 4 返还父单预占 / 5 使用 / 6 返还使用 / 7 售后。
迁移关注集合 MIG_TYPE = {0,1,3,5,6}（**不含拆单 2、售后 7**，binlog 类型过滤据此，BR-DSP-023）。

### 售后归还状态 ReturnStateEnum（ReturnStateEnum.java:9-22）

0 初始化 / 1 计算完成 / 2 已冻结 / 3 待扣款 / 4 已释放 / 5 已扣除 / 6 已扣款。
迁移关注 MIG_STATE = {2 已冻结, 5 已扣除}（binlog 售后单过滤据此 + return_type=0，BR-DSP-024）。

### 积分交易类型 TransTypeEnum（TransTypeEnum.java:6-73）

发豆类 1001-1003；扣豆类 2001-2004；冻结类 2005 冻结 / 2006 冻结回滚 / 2007 冻结使用 / 2008 取消冻结使用 / 2009 冻结售后使用 / 2010 发豆子流水。
冻结后可用类型 FREEZE_SUPPORT_USE_TYPE = {2007, 2009}。
- back_amount 修正（冻结 2005）：已退额 = 同源回滚(2006)+使用(2007) 绝对值之和。[BR-DSP-033]
- back_amount 修正（使用 2007）：已退额 = 取消使用(2008) 绝对值之和。[BR-DSP-034]
- 售后单交易号/金额按归还状态分流：FROZEN→冻结(2005)、DEDUCTED_BEAN→冻结售后使用(2009)且金额取负、其他→冻结回滚(2006)。[BR-DSP-035]

### 变更类型 ChangeTypeEnum（ChangeTypeEnum.java:6-9）

INSERT / UPDATE / DELETE；DELETE 取 beforeRows，其余取 afterRows。[BinlogMqVo.java:28-42]
ES 同步：DELETE→deleteDocs，其余→updateIndexes。[BR-DSP-031]

## 金额口径换算

- 京采豆以元（带小数）存、积分以分存：京采豆金额入积分库统一 ×100（元→分），余额/流水/售后金额均按此换算。[BR-DSP-030; DBTableMapperConfig.java:61-63,153-155,210-213,299-308]
- 对账比较：京采豆聚合余额 ×100 取整后再与积分余额字符串比较。[BR-DSP-011]
