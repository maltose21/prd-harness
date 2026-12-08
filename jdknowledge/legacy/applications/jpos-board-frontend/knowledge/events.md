# jpos-board-frontend 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：arch-analysis §7。

## 无 MQ 事件

本仓为纯前端展示层，**不涉及任何 JSF/MQ/RPC**。全部对外交互为浏览器侧 HTTP（GET 拉数 + 表单 POST 下载/上传），无消息队列生产/消费、无事件发布订阅。[arch-analysis §7：「本仓不涉及 JSF/MQ/RPC，全部为浏览器侧 HTTP」]

## 前端「定时/轮询」机制（非 MQ，仅供对照）

| 机制 | 触发时机 | 行为 | 来源 |
|------|---------|------|------|
| 实时数据轮询 | 概览页加载后每 30 秒 | 定时器轮询 GET /realtime 刷新今日发豆/回收豆量（硬编码 30000ms） | index.js:10,479-481，BR-BDF-06 |

> 说明：上述为前端 `setInterval` 轮询，不是消息事件；列此仅为避免与"实时推送/事件驱动"混淆。后端若有 MQ（如台账同步、过期提醒），均在 jpos-board 及账务侧（jifen-soa / marketingbeans），不在本仓。
