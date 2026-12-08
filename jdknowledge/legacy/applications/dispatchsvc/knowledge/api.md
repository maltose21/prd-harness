# dispatchsvc 接口契约（api）

> 单应用真实接口事实层。来源：arch-analysis §3/§7 + 源码 file:line 确认。
> 本仓对外接口少（无业务交易接口）：入口主要是定时 Job（内部触发）+ binlog MQ 消费 + 一个运维 JSF provider。
> 技术名仅作 file:line 证据，PRD 输出用业务语言。

## 核心入口表

| 入口 | 类型 | 职责 | file:line | 关联规则 |
|------|------|------|-----------|---------|
| 豆池发放阈值预警 | 定时 Job | 扫描进行中活动规则→派发下游台账判阈值+报警 | WarningActivityTask.executeTask:40-74 | BR-DSP-001~005 |
| 活动规则状态自动流转 | 定时 Job | 扫描到点未更新活动→委托 jpos 改状态 | ActivityRuleStatusTask.executeTask:46-79 | BR-DSP-007/008 |
| 京采豆/积分余额对账 | 定时 Job | 逐 pin 比余额→不一致/缺失报警 | UserAccountsCompareTask.executeTask:51-71 | BR-DSP-011~018 |
| 数据行级全量比对 | 定时 Job | 逐表逐行比字段→差异/缺失报警 | DataCompareTask.executeTask:56-101 | BR-DSP-019~021 |
| 京采豆同步入库 | binlog 消费 handler | binlog→字段映射→幂等 upsert 入积分库 | Binlog2DBCommonHandler.handle:32-79 | BR-DSP-029/030/032 |
| 用户信息同步 ES | binlog 消费 handler | 用户信息变更→ES 增改删 | Binlog2EsMessageHandler.handle:37-70 | BR-DSP-031 |
| binlog 监听 | MQ listener | 监听 binlog→解析→路由 mapper→拦截链→handler | BinlogListener.onMessage:33-59 | BR-DSP-022~028/039/040 |
| back_amount 修正（冻结/使用） | 定时 Job | 重算已退额→不符则修正 | CalculateBackAmountFrozenTask:43-95; CalculateBackAmountUseTask:44-98 | BR-DSP-033/034 |
| 数据修复 | JSF provider | 余额/明细/通用字段修复+查询+插入运维 | RepairDataImpl:30-193 | BR-DSP-036/037 |
| JVM 监控心跳 | 静态注册 | 注册 JVM 信息与心跳 | JvmMonitor:13-22 | — |

## 主流程调用链

### 豆池发放阈值预警（本仓重点）

```
[蓝胖子/Quartz 触发（当前触发器全部注释停用，BR-DSP-009）]
  → WarningActivityTask.executeTask (WarningActivityTask.java:40-74)
    → 默认只取 7鲜站点（site=BU.JD_7FRESH，防 7鲜短信 token 被其他站点占用，:34-35,42-44）
    → 按主键 ID 倒序分段扫描 activity_rule（RangedScanUtil，每段 200 条）
    → queryOnGoingActivity：只查 activity_status=进行中(1) 的规则（ActivityRuleMapper.xml:45-55）
    → 逐条 handle(rule)（:80-88）
       → 把规则（含 issue_threshold_number 发放阈值数量透传）拷成 ActivityRuleVo
       → [JSF 下游] activityWarningTaskService.handleSingleTask(ruleVo)
            ↳ 阈值是否达到的判定 + 短信报警 在下游 marketing-bean 台账服务内完成（本仓不持有，BR-DSP-003）
       → 单条失败被 try/catch 隔离，仅记 rule id 错误日志，不中断整批（BR-DSP-005）
```

### 活动规则状态自动流转

```
ActivityRuleStatusTask.executeTask (ActivityRuleStatusTask.java:46-79)
  → 默认 7鲜站点
  → queryUnreasonableStatusActivity：SQL 内 CASE 算目标状态（ActivityRuleMapper.xml:70-86）
       · end_date<now 且 进行中(1) → 已结束(-1)
       · start_date<now 且 未进行(0/CREATED) → 进行中(1)
  → [JSF 下游] activityRuleJsfFacade.updateActivityRuleStatus(request)（:90，委托 jpos 中间件落库）
```

### 京采豆/积分余额一致性对账

```
UserAccountsCompareTask.executeTask (UserAccountsCompareTask.java:51-71)
  → 取 pin 来源：queryPinType=1 京采豆表 / =2 积分表（线上=2，表名 useraccounts，:38-39,58-62）
  → 从积分侧取 pin 时遍历 200 张分表 + 每数据源，按 points_type=7 去重（:142-163）
  → doCompare 逐 pin（:74-123）
       · pin 统一转小写参与查询比较（:81）
       · 京采豆聚合余额 ×100 取整 → 与积分余额字符串比较（:93-94,114）
       · 任一侧缺失 → 报警（jcd/jifen is not exists，:85-91,101-107）
       · 不一致 → UMP businessAlarm（key=compareCommonHandler，:114-119）
       · 命中测试 pin 白名单 → 跳过报警（:43-49,87,103,116）
```

## 核心入参出参（业务语言）

> 本仓多为内部 Job 与同步链路，对外业务入参出参极少。以下按业务视角描述。

- **豆池预警派发**：
  - 传什么（向下游台账）：一条"进行中"的活动规则全量信息（含**发放阈值数量**、站点、业务分类 ID、风险等级等）。
  - 返回什么：本仓不接收阈值判定结果，派发即结束；阈值达到与否、是否发短信由下游台账决定。
- **余额对账报警**：
  - 传什么（向 UMP）：京采豆侧余额、积分侧余额、用户标识 pin、来源表名。
  - 触发什么：余额不一致或任一侧账户缺失时的业务报警。
- **数据修复（运维 JSF）**：
  - 传什么：修复目标（pin/账户/明细标识）、修复字段、查询 SQL（仅允许 select 开头）。
  - 返回什么：修复/查询结果；非 select 查询返回 "error sql"（基础防写保护，BR-DSP-036）。

## 跨系统接口

### 接收（作为被调方）

| 调用方 | 入口 | 场景 | file:line |
|--------|------|------|-----------|
| 京采豆 B2B 财务系统 | binlogListener（JMQ topic=b2bFinanceSync） | 数据变更实时同步 | spring-config-jmq.xml:16-19; dispatchsvc.properties:16 |
| 运维工具 | RepairData JSF provider（alias=test） | 数据修复运维 | spring-jsf.xml:27-30 |
| 蓝胖子/Quartz | 各定时 Job（触发器当前全部注释） | 巡检调度 | spring-config-service.xml:11-23 |

### 发起（作为调用方）

| 调用方(dispatchsvc) | 被调方 | 场景 | file:line |
|--------------------|--------|------|-----------|
| WarningActivityTask | marketing-bean 台账（ActivityWarningTaskService.handleSingleTask） | 豆池阈值预警判定+短信报警 | WarningActivityTask.java:84; spring-jsf.xml:11-14 |
| Binlog2EsMessageHandler | marketing-bean ES 服务（EsCommonService.updateIndexes/deleteDocs） | 用户索引增改删 | Binlog2EsMessageHandler.java:55,57; spring-jsf.xml:16-19 |
| ActivityRuleStatusTask | jpos 中间件（ActivityRuleJsfFacade.updateActivityRuleStatus） | 活动规则状态落库 | ActivityRuleStatusTask.java:90; spring-jsf.xml:21-25 |
| Binlog2DBCommonHandler / 对账 / 比对 / backAmount 修正 | 积分中台库 jingbean（JDBC 直写/读分库分表） | 同步入库/对账读 | spring-datasource.xml:127-146 |
| 对账 / 行级比对 | 京采豆库 jcb（JDBC 直读 b2b_rebate_*） | 源数据只读 | spring-datasource.xml:149-155 |
| 各 Job/handler | UMP 监控（businessAlarm/functionError） | 报警与埋点 | UserAccountsCompareTask.java:114-119; JvmMonitor.java:15-17 |
