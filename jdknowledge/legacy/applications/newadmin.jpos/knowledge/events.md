# newadmin.jpos 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：arch-analysis §7（跨系统调用全为 JSF/HTTP/SDK，无 MQ）+ 源码核验。

## 无 MQ 事件（本仓不生产、不消费 MQ）

本仓是**同步式运营后台**：运营人员经 Web Action 触发，所有跨系统交互均为**同步**调用——
OA 提审/撤单（JSF）、财务授权与改起止日（JSF/HTTP）、京豆核心余额/名查重（JSF）、风控查分（JSF）、
ERP/HRM/用户中心/购物豆（HTTP/SDK/JSF）。**未发现任何 MQ 生产者或消费者**。

- 核验：jpos-admin-service + jpos-admin-web 全量扫描 `MqProducer|JmqProducer|producer.send|@JmqListener|onMessage|consumeMessage` → 0 匹配；全仓 `expireMarketingBeanNoticeTopic|jmq|rocketmq|kafka` → 0 匹配。
- 结论与 arch-analysis §7 一致：下游 9 个系统的交互方式分别为 JSF / HTTP / SDK，无 MQ 列项。

## 易混点：本仓"配置推送策略"≠ 本仓"发推送 MQ"

- 过期推送人群策略配置（PushManageServiceImpl.java:91-342）只是**把 APP/短信/AI 外呼策略落库为配置**（推送类型枚举 EPushTypeEnums：1 APP 推送/2 短信/3 AI 外呼），供下游推送系统按策略执行。**本仓不发送推送消息本身**，故不构成 MQ 事件契约。
- 营销豆"即将过期提醒"等 MQ 落点在京豆核心/营销豆侧（marketingbeans），不在本仓（参见 marketingbeans/events.md）。本仓只配置过期规则与推送人群策略，不触发过期/提醒 MQ。

## 异步处理（非 MQ，附记）

- 当日/历史收支统计为**读路径**：从 JIMDB 按"年_月_日_活动ID"键取已聚合的发放/收入数（ActivityServiceImpl.java:1230-1241/1599-1623），聚合写入由下游系统完成，本仓不写不发 MQ。
- 消息精灵等到账通知类异步推送由京豆核心侧定时任务触发（见 jifen-soa/events.md），与本仓无关。
