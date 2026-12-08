---
name: sep-language-compliance
description: 独立核验 PRD 是否纯业务语言、零技术术语——重点抓 grep 硬拦截漏掉的"业务伪装型"软技术表达（如"调用链路""异步回调""降级兜底"）。是 deliver Phase 3 两维验证中管"语言干不干净"的一维。只判语言合规，不判结构完整（那是 completeness-checker）、不改 PRD。
when_to_use: |
  - deliver-pipeline Phase 3：与 completeness-checker 并行做交付版 PRD 的 2 维精简验证
  - draft/deliver 需要二次复核 PRD 是否残留技术术语（尤其中文伪装的技术概念）时
context: fork
agent: Explore
effort: max
allowed-tools: ["Read", "Grep"]
---

# language-compliance — 业务语言合规验证（独立判定）

只对着 PRD 文本 + KB 术语白名单判定语言合规，抓 grep 硬拦截绕过的技术语言——尤其"业务伪装型"技术表达。与 completeness-checker 并行运行。

## 流程

1. 读 PRD 产出文件
2. 逐行扫技术术语

### 检查类别

**A. 硬技术术语（应已被 hook 拦截，二次复核）**
- Java 类/接口/方法名（CamelCase + Service/Strategy/Controller/Mapper/Handler/Impl/Factory/DAO/DTO/VO/BO/PO/Enum/Info/Query/Facade/Manager/Processor/Provider/Client/Task/Job）
- Java 类型声明（String, Integer, Long, BigDecimal, Boolean, List<>, Map<>）
- 域专属禁用名：ExchangeOrderDomainService, ExchangeWareTypeEnum, CheckChainFactory, SagaStateMachineFactory, PayTypeEnum
- HTTP 状态码（200, 404, 500）
- 数据库表名（snake_case + order/account/record/log/config/info/detail/item/stock/rule/status/history/relation/exchange/point/ware/activity/coupon/rights/task/job/batch/schedule 等后缀）
- API 路径（/api/xxx, /rpc/xxx）
- 中间件/实现组件词：MQ/RPC/JSF/JMQ/SOA/Redis/Tair/MySQL/ElasticSearch/Elasticsearch/worker/handler

**B. 软技术表达（本 skill 的真正价值）**
中文或半业务语言伪装的技术概念：

| 模式 | 例子 | 业务替代 |
|---------|---------|---------------------|
| 调用链路 | "用户发起兑换的调用链路" | "兑换流程的处理步骤" |
| 异步回调 | "异步回调通知" | "后续通知" or "处理完成后通知" |
| 降级兜底 | "系统降级兜底方案" | "异常情况下的替代方案" |
| 熔断 | "触发熔断" | "触发保护机制" |
| 缓存 | "读取缓存" | "读取已保存的信息" |
| 分布式锁 | "加分布式锁" | "确保同一时间只有一个操作" |
| MQ/JMQ/消息队列 | "发送MQ消息" | "通知下游系统" |
| RPC调用 | "RPC调用失败" | "系统间通信失败" |
| JSF/SOA | "JSF调用/SOA服务" | "系统间能力调用（按业务含义改写）" |
| Redis/Tair/MySQL/ElasticSearch | "读取缓存/查询索引/写入库表" | "读取已保存的信息/保存业务记录/按条件查询" |
| worker/handler/job/task | "worker 执行/handler 处理/job 任务" | "后台任务执行/对应处理步骤" |
| 软删/逻辑删除/物理删除 | "撤销为软删/不物理删除" | "撤销后保留历史记录、从列表隐去、不再执行" |
| 幂等 | — | 可保留：幂等可保留原样，按 Constitution#1 是产品可验收的业务约束 |
| 事务/Saga | "Saga回滚/事务编排" | "失败后自动恢复已完成步骤，保证最终结果一致" |

**C. 代码残留**
- 反引号里的变量名（如 `exchangeId`, `orderId`）
- SQL 片段（SELECT, INSERT, WHERE）
- JSON/XML 片段
- 日志格式串

### 特殊处理

`domains/finance/knowledge/constitution.md` 或 `domains/finance/knowledge/glossary.md` 明确作业务术语使用的词，也不能一律放行：只有用户/业务/测试能直接验收的词（如"幂等"）可保留；实现机制词（如 Saga、事务编排、状态机、缓存分片、BFF）即使在术语表中，也要改写成业务后果/处理规则。

## 输出格式

见 [template.md](template.md)。
