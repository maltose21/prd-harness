# dispatchsvc 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：arch-analysis §6/§7 + 源码确认。

## 接收的 MQ（上游 → 本仓）

| MQ | topic | 触发时机 | 消费方/处理 | file:line |
|----|-------|---------|------------|-----------|
| 京采豆 binlog 同步消息 | b2bFinanceSync | 京采豆 B2B 财务系统数据变更（INSERT/UPDATE/DELETE） | binlogListener → 解析 → 路由 mapper → 拦截链 → handler 同步入库/ES | spring-config-jmq.xml:16-19; dispatchsvc.properties:16; BinlogListener.java:33-59 |

binlog 消息消费要点：
- 一条变更可能命中多个 mapper（按表名 isSupport 匹配），分别处理。[BR-DSP-039]
- 变更类型决定取数：DELETE 取 beforeRows，INSERT/UPDATE 取 afterRows。[BinlogMqVo.java:28-42, data-model 枚举段]
- 进入 handler 前经拦截链：版本过滤→数据类型过滤→UMP 埋点→售后单补充→操作记录补充。[BR-DSP-022~028/040]

## 发起的报警/同步信号（本仓 → 下游）

> 本仓"报警"主要走 UMP businessAlarm/functionError（监控信号，非业务 MQ），列入此处以明确事件流向。

| 信号 | 类型 | 触发条件 | 落点 | file:line |
|------|------|---------|------|-----------|
| 余额对账不一致报警 | UMP businessAlarm | 京采豆余额≠积分余额，或任一侧账户缺失 | UMP（key=compareCommonHandler） | UserAccountsCompareTask.java:114-119,85-91,101-107 |
| 行级比对差异报警 | UMP businessAlarm | 目标库字段值与源不符，或目标缺失（des data is not exists） | UMP（key=compareCommonHandler） | CompareCommonHandler.java:68-117 |
| binlog 处理异常上报 | UMP functionError | 拦截链/handler 抛异常 | UMP | BinLogUmpInterceptor.java:17-34 |
| JVM 信息/心跳 | UMP register/heartbeat | 启动静态块注册 | UMP | JvmMonitor.java:13-22 |

## ES 索引同步（本仓 → marketing-bean ES 服务，JSF 非 MQ）

| 动作 | 触发 | 下游 | file:line |
|------|------|------|-----------|
| 用户索引删除 deleteDocs | binlog 为删除型变更 | EsCommonService.deleteDocs | Binlog2EsMessageHandler.java:52-59 |
| 用户索引增改 updateIndexes | binlog 为新增/更新变更 | EsCommonService.updateIndexes | Binlog2EsMessageHandler.java:52-59 |

> 下游返回非 0000 视为失败抛异常。[BR-DSP-031, CommonConstants.java:8]

## bean-data 子应用 MQ（独立应用，非本主 worker）

> bean-data/data-migration-bmall 是独立 SpringBoot 迁移应用，消费京喜/兑欧/一腾/青旅商城 DRC binlog MQ → 调 jpos 台账发/扣豆。与"豆池报警"主题无关，此处仅登记存在，规则不在本仓 business-rules 展开。[arch-analysis §2/§7/§10]

| MQ | 上游 | 处理 | file:line |
|----|------|------|-----------|
| 商城京豆迁移 binlog | 京喜/兑欧/一腾/青旅 DRC | 各 MessageListener → JingBeanJsfFacade.incomeBeans/consumeBeans | bean-data/.../spring-mq-consumer.xml; JingXiMoveIncomeBeansMessageListener.java:104 |
