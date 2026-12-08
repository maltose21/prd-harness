# points-expire 核心数据模型与状态机

> 单应用真实数据模型/状态机事实层。来源：docs/training/arch-analysis/10-points_expire.md §5/§8 + 源码。
> 本仓只持有"过期计算中间结果表 + 推送日志表"；短信区间配置表（configuration）只读自 jingBeanJpos 库（jpos 中台/jifen-soa 所有）；京豆主账本/台账流水归台账系统（balance 域 / marketingbeans），本仓只读访问。

## 本仓持有的表

### user_year_balance（过期信息表，分库分表 $[dynamic]$）— 本仓唯一写入的核心台账
| 字段 | 含义 |
|------|------|
| pin / tenant_id / site / points_type / account_no / db_table | 用户与积分类型维度、库_表路由标识 |
| year | 过期年份 |
| year_balance | 年底余额（三库流水 FIFO 聚合结果） |
| year_expend_beans | 年度支出（1-11月） |
| last_month_expire_beans | 12月支出 |
| expire_beans | 预计过期数（= 上述三项之和，<=0 归 0） |
| real_expire_beans | 真实过期数（扣除执行后回写） |
| expire_time | 过期时间（统一为当年 12-31 23:59:59） |
| status | 状态机（见下） |
| remark / batch_no | 备注 / 计算批次号 |

> 查询：queryForLatestList 按 expire_beans desc 排序（扣除任务优先处理大额用户）。UserYearBalanceMapper.xml:77-107。

### message_push_log（推送日志表）
- 记录每次 APP/短信推送结果，按推送类型（APP/SMS）+ 推送状态（见下）落库。

## 只读访问的表（外部系统所有，本仓只读）

| 表 | 关键字段 | 用途 |
|----|---------|------|
| 台账流水表（当前库 + 历史归档 + 特殊归档，分库分表，台账系统所有） | pin / accounttype(1用户/2业务) / amount(总额) / marketing_amount(营销豆额) / commonAmount(普通豆额=amount−marketing_amount) / transactioncode / createdate | 三库聚合算年底余额与支出；仅取 accounttype=1 |
| 台账账户表（台账系统所有） | pin / balance / account_no / updatedate | yearOffset=0 时按 updatedate 月份筛活跃账户 |
| configuration（短信金额区间配置表，jingBeanJpos 库，jpos 中台/jifen-soa 所有） | ConfigurationValueJson{minNum, maxNum, taskPlanId, url} | 过期数落入区间 (minNum, maxNum] 才发短信，据区间取模板ID(taskPlanId)。本仓仅 selectByKey 只读消费（@DataSourceRouter("jingBeanJposRead")），不持有不写入。匹配规则 ConfigurationServiceImpl:76-97（BR-EXP-018） |

> 普通豆金额口径：单条流水普通豆额 = 交易总额 − 营销豆额；营销豆额为空则普通豆额=总额。TransactionDetailEntity.java:89-99（BR-EXP-005）。

## 过期信息表状态机（UserYearBalanceEnums.java:10-56）

| 码 | 状态 | 含义 | 终态? | 写入位置 |
|----|------|------|------|---------|
| 0 | 初始值 | 不参与逻辑 | — | — |
| 1 | 计算年底余额成功 | 余额任务产出（yearOffset=0 时为扣除任务入口状态） | 否 | UserYearBalanceBeansCalcHandler.java:173 |
| 2 | 计算年底余额失败 | 余额任务异常（可重试） | 否 | UserYearBalanceBeansCalcHandler.java:96 |
| 3 | 计算年度收支成功 | 年度支出任务产出（1-11月） | 否 | UserYearStatisticsCalcHandler.java:328 |
| 4 | 计算年度收支失败 | 可重试 | 否 | UserYearStatisticsCalcHandler.java:135 |
| 5 | 计算最后一个月支出成功 | 12月支出任务产出（扣除任务入口状态） | 否 | UserYearStatisticsCalcHandler.java:347 |
| 6 | 计算最后一个月支出失败 | 可重试 | 否 | UserYearStatisticsCalcHandler.java:165 |
| 7 | 扣除成功 | 含重复扣除、无可扣除均归此 | **是** | UserExpireBeansDeductHandler.java:271,280,289 |
| 8 | 扣除失败 | 重试任务查此状态重跑 | 否（可重试） | UserExpireBeansDeductHandler.java:258,262 |
| 9 | 无过期京豆 | 过期数<=0 / 过期前用掉 | **是** | UserYearStatisticsCalcHandler.java:332,351 |
| 10 | 总代用户 | 永不过期 | **是** | UserYearStatisticsCalcHandler.java:185 |

**正常流转**：
```
1(年底余额) → 3(年度收支) → 5(12月支出) → [总代校验可转 10] → 7/8(扣除)
任意步预计过期数 <= 0 → 9(无过期京豆)
扣除任务入口要求状态=5（yearOffset=0 特例时入口状态=1，UserExpireBeansDeductTaskServiceImpl.java:152-162）
8(扣除失败) --重试任务--> 重跑扣除 → 7/8
```

## 推送日志状态（MessagePushLogStatusEnums.java）
| 码 | 状态 |
|----|------|
| 1 | 推送成功 |
| 2 | 推送失败 |
| 3 | 无需推送-京豆余额为0 |
| 4 | 无需推送-未命中短信区间 |

推送类型枚举（PushTypeEnums）：APP / SMS。

## 台账扣豆返回码（JingBeanResultCode.java，本仓据此分支处理）
| 码 | 含义 | 本仓处理 |
|----|------|---------|
| 0000 | 成功 | 状态置 扣除成功(7) |
| 0003 | 余额不足 | 查实时余额，按 min(余额,过期数) 重扣到 0（BR-EXP-010） |
| 0004 | 重复操作 | 视为扣除成功(7)（BR-EXP-009 幂等） |
| 0010 | 超京豆池 | 异常路径 |
| 00014 | 超风控 | 异常路径 |
| 1001 | 无可扣除 | 置成功 |
| 1002 | 模拟扣豆 | realDeductSwitch 关时返回，**不更新过期表状态**（BR-EXP-013） |
| 1003 | 支出对比不一致 | 拒绝扣除，状态置 扣除失败(8)（BR-EXP-012） |
| 9999 | 系统异常 | 异常路径 |

## 多积分类型枚举（PointsTypeEnums.java:10-64，13 个）
主站/京喜/体育/伊藤/青绿/碳/7鲜/首航/天地汇等。关键控制字段：
- yearOffset：过期哪一年（主站=-1 过去年；体育/爱到佳等=0 过当年）
- historyBackup：是否查历史归档库
- useLowCase：分库分表路由前 pin 是否转小写
- site：站点标识（主站文案/补偿等多处硬编码主站判断）
