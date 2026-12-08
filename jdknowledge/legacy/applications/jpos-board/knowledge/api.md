# jpos-board 接口契约（api）

> 单应用真实接口事实层。来源：docs/training/arch-analysis/14-jpos_board.md 第 3/7 节 + 抽样核对源码（FinanceDetailJmqListener / RealTimeDataServiceImpl / JposBoardServiceImpl / JposBoardService 接口，行号一致）。
> 全文业务语言为主；类名/方法名仅作 file:line 证据。看板为读多写少，入口分"对内 HTTP 看板查询"+"对外 JSF 契约"+"JMQ 消费"三类。

## 核心 Service 入口（jpos-board 侧）

| 入口（实现类） | 职责 | 关联规则 |
|------|------|---------|
| RealTimeDataServiceImpl | 实时收发累计（接收 + 查询） | BR-BOARD-01~05 |
| ActivityServiceImpl | 活动聚合：豆池→ERP 映射、监控、状态聚合、对外每日发豆查询 | BR-BOARD-06, 14~23 |
| JingBeanBusinessServiceImpl | 京豆业务统计（PIN/活动/统计类型维度）+ TOP 排名 | BR-BOARD-30~33, 36, 41 |
| UserActiveRatioServiceImpl | 用户活跃度 5 档阶梯 | BR-BOARD-27 |
| UserHoldRatio(New)ServiceImpl | 用户持有量阶梯（15 档新/6 档旧） | BR-BOARD-24 |
| UserIncomeExpenditureStatService | 用户领豆 8 档/花豆 9 档阶梯 | BR-BOARD-25 |
| ActivityIncomeExpendStatService | 活动发豆 8 档/回收 5 档阶梯 | BR-BOARD-26 |
| UserBeansDetailServiceImpl | 高持豆（>1万）用户明细 | BR-BOARD-28/29 |
| YearDataServiceImpl | 年度京豆汇总（Redis 覆盖式） | BR-BOARD-40 |
| DataAuthServiceImpl | 数据权限解析/配置 | BR-BOARD-10/11 |
| JposBoardServiceImpl（对外 JSF） | 豆池报警落库 + 每日发豆数据查询 | BR-BOARD-07/08/09 |
| ActivityAlarmLogServiceImpl | 报警日志增删查 | BR-BOARD-07 |
| DeleteStatDataServiceImpl | 历史数据定时清理 | BR-BOARD-34/35 |
| DeptServiceImpl | 活动申请人部门信息同步 | BR-BOARD-37 |

## 实时收发数据主流程（JMQ → Redis 累加）

```
财务京豆系统 → JMQ 推送交易明细
  → FinanceDetailJmqListener.onMessage（消息入口，逐条 handleMessage）
  → RealTimeDataServiceImpl.receiveFinanceDetail：
       ① 以"交易号"为锁键 setNX 加锁（10 分钟 TTL），已处理过的交易号直接跳过 [BR-BOARD-01]
       ② 由豆池业务编号反查活动申请人 ERP（getActivityErpByBussinessId）[BR-BOARD-05/06]
       ③ amount>0 → 取绝对值累加"支出/发豆"（EXPEND_SUM）；amount≤0 → 累加"收入/回收豆"（INCOME_SUM）[BR-BOARD-02]
       ④ 分别累加"全部"维度与"申请人 ERP"维度（ERP 为空只计全部）[BR-BOARD-05]
       ⑤ 每次 incrBy 后重置 3 天过期时间 [BR-BOARD-03]
  → [看板查询] RealTimeDataController → queryData(erp, date)：
       读累计值，为负取绝对值返回（防御性保证非负）[BR-BOARD-04]
```

**实时看板查询入参**：统计日期 + 维度（"全部"传空 ERP / 指定活动申请人 ERP）。
**实时看板查询出参**：当日发豆量、当日回收量、领豆 UV、花豆 UV。

## 历史明细统计主流程（京豆系统明细 JSF → 过滤聚合）

```
运营人员 → HTTP（SSO + 数据权限拦截）→ JingBeanBusinessController
  → JingBeanBusinessServiceImpl：
       ① 调京豆系统明细接口 detailBeans（带 callerId_businessId_pin_key 的 MD5 签名）[BR-BOARD-36]
       ② 按 PIN 分页拉取（页大小 20），返回码非 0000 即终止并记错 [BR-BOARD-32]
       ③ 历史明细六维过滤：申请人 ERP / 一二级部门 / 一二级业务分类 / 活动编号 [BR-BOARD-33]
       ④ 合计/平均/领花豆 UV 比 + 分页 + Excel 导出
  → TOP 排名：事业部 TOP5 / 业务分类 TOP10，超名次合并"其他" [BR-BOARD-30/31]
```

**历史明细查询入参**：维度（PIN / 活动 ID / 统计类型）+ 时间范围 + 部门/业务分类/活动编号筛选 + 数据权限上下文（ERP）。
**历史明细查询出参**：分维度收支明细列表、合计、平均、领花豆 UV 比（UV 在历史明细场景按单流水计退化为 1，与实时 Redis UV 口径不同，见 data-model.md）。

## 活动监控/聚合主流程（运营平台库只读 + 定时聚合）

```
[实时监控] ActivityMonitorController → ActivityServiceImpl.activityMonitor：
   降级开关命中直接返回空 [BR-BOARD-14] → 读 60 秒缓存命中即返回 [BR-BOARD-15]
   → 多数据源切到运营平台库只读，统计生效中活动数（订单/接口/定向 [BR-BOARD-16]、审批中/通过/驳回 [BR-BOARD-17]）
   → 临期未审批预警（deadline=now+审批截止天数）[BR-BOARD-18] + 已到开始时间未审批预警（剔除白名单）[BR-BOARD-19]
   → 写回缓存 60 秒
[定时聚合] ActivityCalcTask → ActivityServiceImpl 状态聚合：
   前置校验昨天活动数>0 [BR-BOARD-22] → 清理昨天旧统计（每批 1000）[BR-BOARD-23]
   → 分页 200 条/页按 4 个时间窗口（昨天/7天/15天/30天）聚合收支 [BR-BOARD-21] → 回填活跃标志位 [BR-BOARD-20]
```

## 跨系统接口

### 接收（作为被调方）

| 调用方 | 入口 | 方式 | 场景 | 来源 |
|--------|------|------|------|------|
| 财务京豆系统 | FinanceDetailJmqListener.onMessage | JMQ 消费（topic 配置 jpos.board.jmq.consumer.topic.financeDetail） | 接收京豆交易明细做实时累计 | FinanceDetailJmqListener.java:40-46 |
| 其他系统（豆池监控方） | JposBoardService.addActivityAlarmLog | JSF | 上报豆池余额不足报警（落库） | impl/JposBoardServiceImpl.java:44 + spring-jsf.xml:41 |
| 其他系统 | JposBoardService.queryBoardActivityDayStat | JSF | 查询指定豆池每日发豆数据 | impl/JposBoardServiceImpl.java:92 |
| 运营人员（浏览器） | 18 个 Controller（+1 个 @ControllerAdvice 全局响应包装） | HTTP（SSO + 数据权限拦截） | 看板查询与导出 | web/controller/ |

**对外 JSF 契约（jpos-board-export，本仓提供）**：
- `addActivityAlarmLog`：入参=活动 ID + 报警余额阈值 + 当前余额 + 豆池业务编号 + 可用天数 + 日期 + 原因（任一为空返回参数非法）[BR-BOARD-08]；同 businessId+date 幂等返回已有记录 ID [BR-BOARD-07]。
- `queryBoardActivityDayStat`：入参=豆池业务编号 + 起止日期（须 yyyy-MM-dd 可解析，缺一不可）[BR-BOARD-09]；出参=每日发豆量列表。

### 发起（作为调用方，均只读）

| 调用方(jpos-board) | 被调方 | 方式 | 场景 | 来源 |
|-----------------|--------|------|------|------|
| ActivityServiceImpl | 京豆运营平台数据库 | 多数据源直连只读（数据源路由注解切到 jposDataSource） | 查活动基本信息/状态/类型/审批/起止时间 | ActivityServiceImpl.java:90,135,141 + spring-database.xml |
| JingBeanBusinessServiceImpl / UserJingBeanServiceImpl | 京豆系统 JingBeanJsfFacade | JSF detailBeans（带 MD5 签名） | 查用户京豆交易流水明细 | JingBeanBusinessServiceImpl.java:355 / UserJingBeanServiceImpl.java:350 |
| DeptServiceImpl | HR 组织服务 HrOrganizationService | JSF（带签名） | 查部门名称 / 按 ERP 查组织 | DeptServiceImpl.java:138,170 |
| （部门同步辅助） | HR 用户服务 HrUserService | JSF | 查用户信息 | spring-jsf.xml:hrUserService |
| 数据权限拦截器 | 单点登录 SsoService | JSF | 运营人员登录鉴权 | spring-jsf.xml:ssoService |
