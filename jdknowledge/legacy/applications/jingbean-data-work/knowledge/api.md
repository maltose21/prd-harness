# jingbean-data-work 接口契约（api）

> 单应用真实接口事实层。来源：arch-analysis §3/§7 + 仓库源码逐文件确认。
> 本仓为**无对外业务 API 的 MQ 消费 worker**：核心"入口"是两个 JMQ 消费监听器 + 一个出站台账 RPC 封装 + 一个运维诊断 HTTP 接口。

## 核心入口（jingbean-data-work 侧）

| 入口 | 类型 | 职责 | 关联规则 |
|------|------|------|---------|
| IncomeExpendMqListener | JMQ 消费监听 | 日收支统计消费入口（主站京豆 JSON / 商业化积分 binlog 双源） | BR-DW-01~18, BR-DW-22, BR-DW-23 |
| UserMontStatDrcMqMessageListener | JMQ 消费监听 | 月收支统计表变更日志消费入口（重跑补录） | BR-DW-19, BR-DW-20, BR-DW-21, BR-DW-22 |
| IncomeExpendService.handle | 业务处理 | 日维度：拆收支/豆种 → 组装台账请求 → 调台账保存 | BR-DW-01~06, BR-DW-14 |
| ReRunIncomeExpendMonthService.handle | 业务处理 | 月维度：逐行组装 → 调台账"仅新增" | BR-DW-19, BR-DW-20 |
| UserStatisticsRpc | 出站 RPC 封装 | 调台账系统三方法（保存或更新/仅保存/更新） | BR-DW-14, BR-DW-19 |
| DuccToolController | HTTP 诊断 | 查看过滤开关/时间范围配置及格式校验（运维自查） | BR-DW-15, BR-DW-16 |

> 无对外业务 RPC Provider。本仓仅作为 JMQ 消费方（被动触发）+ JSF 消费方（主动出站调台账）。诊断接口非业务接口。

## 主流程调用链——日收支统计

```
[JMQ 消费] IncomeExpendMqListener.onMessage（topic=mJingbean_sysmess）
  → buildJingbeanSysmessEntity：按部署配置 incomeExpend.handlerMessage.type 路由
        type=1 主站京豆 → JSON 文本直接反序列化为交易流水实体
        type=2 商业化积分 → 数据库变更日志逐列解析（仅取变更后镜像列 afterColumns）
        非 1/2 → 抛异常拒绝处理（防误配静默丢数）
  → 逐笔 checkFilterIncomeExpendMq：过滤开关命中时间范围 → 丢弃该消息
  → handleMessageCommon：
        ① 消息去重（以消息业务号 SETNX，抢占失败=重复消费，记录并跳过）
        ② 用户级互斥锁（以"账户号+pin" SETNX，抢占失败=并发，删去重键后抛异常可重投）
        ③ IncomeExpendService.handle（成功/异常 finally 均删去重键与锁键）
  → IncomeExpendService.handle：
        buildUserStatisticsRequestDTO：
            幂等键 = pin + 交易号
            金额 > 0 → 记收入三值（总/营销/普通）；金额 ≤ 0 → 记支出三值（沿用负号）
            普通豆额 = 交易总额 − 营销豆额（营销豆额 null 按 0）
            积分类型/站点/租户为空 → 回退部署默认值（0 / 301 / 1024）
        → 调台账"保存或更新"
        → 台账返回 0000 或 0004 → 成功；其余 → 抛异常 → MQ 重投
```

## 主流程调用链——月收支统计重跑补录

```
[JMQ 消费] UserMontStatDrcMqMessageListener.onMessage（topic=mJingbean_sysmess2）
  → 反序列化数据库变更日志 → 逐行取变更后镜像列
  → 组装月维度台账请求（收支六值/统计类型/站点/租户/幂等键/日期 yyyyMM/积分类型/账户号）
        账户号为空或字面量 "null"（不分大小写）→ 不回填该字段
  → ReRunIncomeExpendMonthService.handle：
        → 调台账"仅保存"（save，不调"保存或更新"）→ 已存在记录不被覆盖
        → 台账返回 0000 或 0004 → 成功；其余 → 抛异常 → MQ 重投
  说明：月维度无去重、无互斥锁，逐行直接落账（依赖台账侧幂等键去重）
```

## 核心入参出参（业务语言）

**日收支消费入参（来自交易流水）**：交易号、用户pin、交易金额、营销豆金额、创建日期；商业化源补充站点、积分类型、账户号、租户、交易类型、操作后余额、变更类型。
**写台账出参（组装结果）**：幂等键(pin+交易号)、pin、账户号、收入三值(总/普通/营销)或支出三值、日期、统计类型、积分类型、站点、租户。
**月重跑入参（来自月统计表变更）**：pin、收支六值、统计类型、站点、租户、幂等键、日期(yyyyMM)、积分类型、账户号。
**诊断接口出参**：过滤开关状态 + 过滤时间段配置 + 时间格式校验结果（纯文本）。

## 跨系统接口

**接收（作为被调方 / 消费方）**：

| 调用方 | 入口 | 渠道 | 场景 | 来源 |
|--------|------|------|------|------|
| 主站京豆交易流水 | IncomeExpendMqListener | JMQ topic `mJingbean_sysmess`（JSON，部署 type=1） | 日收支统计 | spring-mq-consumer.xml:14-17 + application-dev.properties:19,22 |
| 商业化积分台账库变更日志 | IncomeExpendMqListener | JMQ topic `mJingbean_sysmess`（binlake/DRC，部署 type=2） | 日收支统计 | IncomeExpendMqListener.java:91-160 |
| 月收支统计表变更日志 | UserMontStatDrcMqMessageListener | JMQ topic `mJingbean_sysmess2`（binlake/DRC） | 月收支重跑补录 | spring-mq-consumer.xml:19-22 + application-dev.properties:20 |
| 运维 | DuccToolController | HTTP GET `duccTool/getFilterIncomeExpendMqConfig` | 配置自查（非业务） | DuccToolController.java:20,32 |

**发起（作为调用方 / 出站）**：

| 调用方(本仓) | 被调方 | 渠道 | 场景 | 来源 |
|-------------|--------|------|------|------|
| UserStatisticsRpcImpl.saveOrUpdateUserStatistics | 京豆台账系统 UserStatisticsJsf | JSF（接口 org.JingBean.core.corejsf.UserStatisticsJsf，实现在 marketingbeans，alias=consume） | 日收支"保存或更新"落账 | UserStatisticsRpcImpl.java:36-51 + spring-config-jsf.xml:9-11 |
| UserStatisticsRpcImpl.saveUserStatistics | 京豆台账系统 UserStatisticsJsf | JSF（同上） | 月重跑"仅保存"补录 | UserStatisticsRpcImpl.java:53-69 |
| UserStatisticsRpcImpl.updateUserStatistics | 京豆台账系统 UserStatisticsJsf | JSF（同上） | "更新"——**已定义但无消费链路调用** | UserStatisticsRpcImpl.java:71-88 |

**基础设施调用**：

| 设施 | 用途 | 来源 |
|------|------|------|
| JIMDB(Redis) | 消息去重（48h 兜底 TTL）+ 用户级互斥锁（40s TTL） | spring-config-jimdb.xml + JimdbKeyEn.java:18,22 |
| DUCC | 过滤开关与时间范围动态下发（实时生效） | spring-config-ducc.xml + DuccConfig.java |
| UMP | MQ 消费与 RPC 调用的性能埋点与异常上报 | UmpKeyEn.java + IncomeExpendMqListener.java:63,75,79 |
