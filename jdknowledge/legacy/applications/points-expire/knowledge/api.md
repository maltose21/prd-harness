# points-expire 接口契约（api）

> 单应用真实接口事实层。来源：docs/training/arch-analysis/10-points_expire.md §3/§7 + 源码 ~/jd-repos/points-expire。
> 技术名（类名/方法/JSF 服务名）仅作 file:line 证据；业务语言为主。

## 核心入口（points-expire 侧）

### 对外实时查询 JSF
| 入口 | 职责 | 关联规则 | 证据 |
|------|------|---------|------|
| 过期豆实时查询门面 | 按用户实时查当前预计过期普通豆数（含参数校验+错误码映射） | BR-EXP-015/016/031 | PointsExpireJsfQueryFacadeImpl.java:55-94 |

### 定时任务入口（调度平台触发，HTTP 手动备用）
| 任务族 | 职责 | 关联规则 | 证据 |
|------|------|---------|------|
| 年底余额计算任务 | 三库流水 FIFO 聚合算年底结余 | BR-EXP-003/004/026/027 | UserYearBalanceBeansCalcTaskServiceImpl.java:113-206 |
| 年度收支计算任务 | 统计次年1月~上月底支出（1-11月） | BR-EXP-002 | UserYearStatisticsCalcTaskServiceImpl.java:111-127（endMonth==0 即12月时跳过，由12月任务单算） |
| 12月支出计算任务 | 单独统计 12-01~12-31 支出 | BR-EXP-002 | UserYearStatisticsLastMonthCalcTaskServiceImpl.java:110-134 |
| 过期扣除任务 | 调台账真实扣豆 | BR-EXP-009/010/011/012/013 | UserExpireBeansDeductTaskServiceImpl.java:152-166 |
| APP 推送任务 | 过期前 APP Push 提醒 | BR-EXP-017/019/020/023 | UserExpireBeansAppPushTaskServiceImpl.java:146-156 |
| 短信推送任务 | 过期前短信提醒 | BR-EXP-018/019/024 | UserExpireBeansSMSPushTaskServiceImpl.java:154-164 |
| 失败重试任务族 | 查失败状态记录重跑（余额/收支/12月/扣除各一） | BR-EXP-022 | UserExpireBeansRetryDeductTaskServiceImpl.java:104-177 |
| HTTP 任务总入口 | 10 个任务手动触发（token + manualSwitch 双闸） | BR-EXP-029 | PointsExpireHandlerController.java:100-108 |

> 所有定时任务类继承 `AbstractTaskService`，由调度平台 coupon-worker-platform 触发；任务入口先判 `taskShardId <= 0` 跳过（分片调度）。CheckGeneralAgentTaskServiceImpl.java:97-103。

## 过期批处理主流程调用链

```
调度平台 coupon-worker-platform（分片 taskShardId）
  ① 年底余额计算任务 → JingBeanExpireBeansCalcServiceImpl.calcUserYearBalance:94-113
       → calcBalanceByPin:283-369（遍历 当前库+历史归档+特殊归档 三套 mapper）
       → 按 (pin, transactionCode, amount) TreeSet 去重 → 累加 commonAmount
       → 落 user_year_balance.year_balance，状态置「计算年底余额成功」(1)
  ② 年度收支计算任务 → calcUserYearStatistics:125-171（1-11月支出）
       → 落 year_expend_beans，状态置「计算年度收支成功」(3)
  ③ 12月支出计算任务 → UserYearStatisticsCalcHandler.calcStatisticsLastMonth:151-173
       → 落 last_month_expire_beans，setUserYearBalanceEntity 算公式
       → 预计过期 = 年底余额 + 年度支出 + 12月支出（<=0 置「无过期京豆」9），状态置「计算最后一个月支出成功」(5)
  ④ 总代用户校验 → checkGeneralAgent/updateGeneralAgent:179-199,391-405（regType=130 → 状态10 不扣）
  ⑤ 过期扣除任务（入口要求状态=5）→ UserExpireBeansDeductHandler
       → [开关开] contrastExpireBeans:127-219 本地支出 vs 月度统计逐月对比，不一致拒扣→状态8+告警
       → [主站] 过期窗口期防超扣补偿:322-338（过期数 + 当年支出）
       → deductExpireBeans:309-396 调台账 normalConsume 扣豆
            返回 0004重复 → 视为成功(7)；0003余额不足 → 查实时余额按 min 扣到0
       → 状态置「扣除成功」(7) / 「扣除失败」(8 可重试)
  ⑥ APP/短信推送任务（过期前一个月，与扣除并行的提醒链路）
       → ExpireBeansPushMessageServiceImpl.pushAppMessage:252-320 / pushSMSMessage:413-497
```

## 过期豆实时查询调用链

```
外部业务系统 → PointsExpireJsfQueryFacadeImpl.queryCommonPointsExpireInfo:55-94（参数校验）
  → JingBeanExpireBeansQueryServiceImpl.queryPointsExpire:105-164
       → [缓存] 过期信息表 JimDB 缓存 TTL 20天（jimDBLowerSwitch 开则直查库）
       → yearOffset=0：直接返回台账当年普通豆余额
       → 否则：年底余额 + 年度支出(截止上月底) + 当月支出；结果<0 返回0
       → 1月特例：过期表无数据时实时查台账算年底余额，年度支出按0计
```

## 核心入参出参（业务语言）

**过期豆实时查询**
- 入参：用户标识(pin) + 站点(site) + 租户(tenantId) + 积分类型(pointsType) + 过期年份偏移(yearOffset)
- 出参：当前预计过期普通豆数（按"次年底过期"口径实时计算，<0 归 0）

**过期扣除（内部任务）**
- 入参：用户标识 + 过期年份 + 积分类型 + 站点 + 预计过期数
- 出参：真实过期扣除数 + 扣除状态（成功/失败/无可扣除/模拟）

## 跨系统接口

接收（作为被调方）：
| 调用方 | 入口 | 场景 | 来源 |
|--------|------|------|------|
| 调度平台 coupon-worker-platform | 各定时任务（AbstractTaskService） | 分片触发过期批处理全流程 | CheckGeneralAgentTaskServiceImpl.java:35,97-103 |
| 外部业务系统 | 过期豆实时查询门面 | 实时查用户预计过期普通豆数 | PointsExpireJsfQueryFacadeImpl.java:55 |
| 运维/手动 | HTTP 任务触发入口 /pointsExpireHandler | 手动触发任务（token+manualSwitch） | PointsExpireHandlerController.java |

发起（作为调用方）— 全部 JSF：
| 被调方 | 场景 | 来源 |
|--------|------|------|
| 京豆台账扩展服务 | normalConsume 扣普通豆 / normalBalance 查普通豆余额 | TransactionResourceExtensionServiceImpl.java:48,77,99 |
| 京豆台账服务 | balance 查总京豆余额（推送前置校验） | TransactionResourceExtensionServiceImpl.java:53,121 |
| 京豆台账营销豆服务 | marketingExpiresBeansList 查近 X 天营销豆过期明细（推送口径合并） | MarketingResourceServiceImpl.java:52,71 |
| 用户月度统计服务 | queryUserStatisticsList 月度收支（对比）/ queryUserStatistics 当月支出 | UserStatisticsQueryServiceImpl.java:44,62,93 |
| 用户信息服务 | getUserIdentificationInfoByPin 总代校验 / getUserBasicInfoByPin 取手机号 / sendTemplateMessage 发短信 | UserInfoServiceImpl.java:42,59,81,119 |
