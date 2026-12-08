# Core 知识：认款/资金认领

> 来源：virtual-card-sdk 代码分析。本文件为代码真相层，PRD 生成时作为首要事实来源。
> 最后更新：2026-06-23

---

## 0. 模块概览

认款（资金认领）支持用户对"已汇款但系统未匹配"的款项发起认领，经 XBP 审批 + 备查系统核款后完成认款。整体是一个**多阶段异步状态流转**链路：创建认领单 → （可选）Agent 智能预审 → XBP 人工审批 → 发 MQ 通知备查系统创建认款申请 → 备查/KA 核款回执 → 终态。

关键实现特征（与旧 Core 的重要差异，已用代码验证）：
1. **创建接口不再内联调用 XBP 创建**——`CreateClaimFundService.doBusiness` 中 `createFlow` 调用已被注释（`CreateClaimFundService.java:106-110`），改为定时任务扫描 `XBP_WAITING` 状态异步补建 XBP 单。
2. **`flowId` 字段在拿到真正 XBP 单号前被复用为"状态标记字段"**（`ClaimFundHelper.java:13` 注释明确），承载 Agent 调用状态机。
3. **新增 Agent（AI）智能预审环节**——在进入 XBP 前可调用外部 Agent 工作流给出审核建议（`ClaimFundBizServiceImpl.processAgentCall/agentCallAndSaveResult`）。
4. **备查申请单创建 RPC 当前为空实现**——`CollectImportServiceRpcImpl.importCollect` 方法体被注释，当前直接返回成功（`CollectImportServiceRpcImpl.java:28-36`）。

---

## 1. JSF / 对外接口

接口：`ClaimFundService`，实现 `ClaimFundServiceImpl`（`@Service("claimFundServiceImpl")`）。
[core:代码分析 ClaimFundService.java 9-41 / ClaimFundServiceImpl.java 24-122]

| 方法 | 业务用途 | 入参 | 出参 | 委派目标 |
|------|---------|------|------|---------|
| createClaimFund | 创建资金认领单（提交认款信息） | ClaimFundParam | Result\<ClaimFundResult\> | CreateClaimFundService |
| queryClaimFundDetail | 查认领单详情（含订单+流程） | ClaimFundQueryParam | Result\<ClaimFundQueryResult\> | QueryClaimFundDetailService |
| queryOrderClaimFund | 按订单查认领单 | OrderClaimFundQueryParam | Result\<OrderClaimFundQueryResult\> | QueryOrderClaimFundService |
| claimXbpCallback | XBP 审批结果回调 | XbpApiCallbackParam | Result\<XbpApiCallbackResult\> | ClaimXbpApiCallBackService |

- 四个方法均带 `@Profiled` 监控，外层 try-catch 统一兜底：任何异常返回 `ResultCodeEnum.SYSTEM_EXCEPTION`。[core:代码分析 ClaimFundServiceImpl.java 58-121]
- 实现采用「门面 + 子 Service」模式，每个子 Service 继承 `AbstractApiProcessService<Param, Result>`，模板方法为 `checkParam` + `doBusiness` + `getMethodName`。[core:代码分析 CreateClaimFundService.java 44 / QueryClaimFundDetailService.java 29]
- **claimXbpCallback 的线上真实入口是 HTTP，非纯 JSF**：server 层 `XbpCalBackController`（`@RestController /api/xbp`）`GET /api/xbp/callback`（param 绑定）委托同一 `ClaimXbpApiCallBackService.execute`；另有 `GET /api/xbp/admin/callback`（md5(ticketId+yyyyMMddHHmm) 校验、强制 status=PASS 的人工兜底）及 kaApply/sendDeal/processExceptionForXbp 测试后门。[core:代码分析 XbpCalBackController]

---

## 2. 创建认领单（CreateClaimFundService）

### 2.1 参数校验 checkParam
[core:代码分析 CreateClaimFundService.java 62-77]

| 校验项 | 规则 | 失败码 |
|--------|------|--------|
| param / pin / orderIdList / remittanceCompany / remittanceTime | 均非空（Preconditions.checkNotNull） | INCOMPLETE(-3) 数据不完整 |
| remittanceTime | 必须能按 `yyyy-MM-dd HH:mm:ss` 解析 | PARAMETER_ERROR(777) 参数异常 |
| orderIdList | 非空且 size ≤ 20 | LIMIT_ENTRIES(777) 服务端限制条数20 |

业务含义：一次认领最多关联 **20 个订单**；汇款时间必须为标准日期时间格式；汇款单位/汇款时间为必填。

### 2.2 主流程 doBusiness
[core:代码分析 CreateClaimFundService.java 79-112]

```
1. 请求级防重：requestIdempotentManager.checkRepeat(convert(param))
   → 命中 → 返回 REPEAT(777) 重复操作
   幂等键 = pin + uuid(=appName + "_" + bizNo) + bizScene(CLAIM_FUND) + status=PROCESS [CommonConvert·convert 13-23]
2. checkParam(param)（再校验一次）
3. 业务级幂等：checkRepeat(param)
   → 已存在进行中认领单 → 直接返回该 claimFundId（不重复建单）
4. 生成 claimFundId = yyyyMMdd + tableIndex(pin) + 序列号(ID_KEY_tableIndex)
5. CalimFundConvert.convert(claimFundId, param, ClaimFundHelper.getClaimFundInitFlowId(metaData))
   → claimFundBizService.create(convert)（事务内插主单+订单+流程）
   ※ createFlow(创建XBP) 已被注释，不在创建接口内联执行
6. 返回 buildResult(claimFundId)，码 SUCCESS(0)
```

- 创建失败（步骤 5 抛异常）返回 `INCOMPLETE(-3)`。[core:代码分析 CreateClaimFundService.java 102-105]
- claimFundId 生成规则：`yyyyMMdd` + 4位分表索引 + 序列号；序列 key = `ClaimConstants.ID_KEY + "_" + tableIndex`。[core:代码分析 CreateClaimFundService.java 143-146]

### 2.3 业务级幂等 checkRepeat（核心逻辑）
[core:代码分析 CreateClaimFundService.java 119-141]

逐条判断条件：
1. 用 `orderIdList` 查 `claimFundOrderManager.queryByOrderIdList(pin, orderIds)`；为空 → 返回 ""（无重复，可建单）。
2. 取出关联的 claimFundIds，查 `claimFundManager.queryByIdList`；为空 → 记录 error 日志并返回 ""（数据不一致，放行）。
3. 过滤 `operatorStatus == OperatorStatusEnum.PROGRESS`（进行中）的认领单。
4. 进行中列表为空 → 返回 ""（历史单已终态，可重新建单）。
5. 进行中列表 **> 1 条** → 抛异常 `PRESENCE_GREATER_ONE`（存在大于1条在途订单）。
6. 恰好 1 条 → 返回该进行中单的 claimFundId（幂等返回，不重复建单）。

业务规则：**同一组订单在「进行中」状态下只能存在一个认领单**；重复提交命中已有进行中单则原样返回其 ID。

### 2.4 初始 flowId（状态标记）规则
[core:代码分析 ClaimFundHelper.java 17-21]

`getClaimFundInitFlowId(metaData)` 决定新建认领单的初始 `flowId`（此时 flowId 作"状态字段"用，非真实 XBP 单号）：

| 条件 | 初始 flowId 标记 | 含义 |
|------|----------------|------|
| `metaData.isXbpAgentOn() == TRUE` | markEnv + `AGENT_STATUS_NEED_CALL` | 需先走 Agent 智能预审 |
| 否则 | markEnv + `XBP_WAITING` | 直接等待 XBP 流程 |

markEnv 为环境标记（`EnvHelper.getAddEnvStr`），用于**预发/线上数据隔离**。

---

## 3. 内部状态机：flowId 作状态字段（关键发现）

在拿到真正 XBP 单号之前，`ClaimFundModel.flowId` 被复用为 Agent/XBP 调用状态标记，全部带环境前缀（`EnvHelper.getAddEnvStr(markEnv, X)`）。涉及常量（`ClaimConstants`）：`AGENT_STATUS_NEED_CALL`、`AGENT_STATUS_CALLING`、`XBP_WAITING`。

### 3.1 flowId 状态枚举（非数据库 status，是 flowId 内的标记）

| flowId 标记 | 含义 | 写入位置 |
|------------|------|---------|
| AGENT_STATUS_NEED_CALL | 需要调用 Agent 预审 | 创建时（Agent 开关开）/ Agent 异常回退 |
| AGENT_STATUS_CALLING | 正在调用 Agent（加锁占用） | processAgentCall 抢锁 |
| XBP_WAITING | 等待 XBP 流程（待补建 XBP 单） | 创建时（开关关）/ Agent 完成/失败兜底 |
| 真实 xbpId | 已创建 XBP 单 | createFlow 调 xbpClientRpc 后回写 |

### 3.2 Agent 预审状态流转
[core:代码分析 ClaimFundBizServiceImpl.java 532-651]

```
AGENT_STATUS_NEED_CALL
   │ processAgentCall 扫描抢锁（modify flowId=CALLING，失败则从本批次移除）
   ▼
AGENT_STATUS_CALLING
   │ agentCallAndSaveResult
   ├─ Agent 开关关 / agentConfigSet 空 → 直接置 XBP_WAITING 返回
   ├─ initAgentModel 初始化失败 → 直接置 XBP_WAITING 返回
   ├─ 调用成功 → 结果存 extendMap(EXTEND_KEY_AGENT_RESULT)，置 XBP_WAITING
   └─ 抛异常 → finally 回退 flowId=AGENT_STATUS_NEED_CALL（等待下次重试）
   ▼
XBP_WAITING（等 processExceptionForXbp 补建 XBP 单）
```

- 抢锁：单条直接执行，多条用 `commonExecutor` 线程池并行（`agentCallAndSaveResult`）。[core:代码分析 ClaimFundBizServiceImpl.java 575-581]
- 异常回退用 finally 保证；若回退（modify）本身也失败，记录严重 error 但不再抛出，避免影响其他任务。[core:代码分析 ClaimFundBizServiceImpl.java 633-649]

---

## 4. 定时任务（扫描类）

三个 Job 均为 Quartz SimpleTrigger（startDelay=1s），Trigger↔Job类↔周期↔方法映射如下。⚠️ **类名与职责倒挂**：`ClaimFundFlowRetryJob` 实为积压报警、`ClaimFundRetryCountJob` 实为补建XBP，以调用的 biz 方法为准。[core:代码分析 spring-config-worker.xml 85-107]

| Trigger | Job 类 | 周期 | 降级开关 | 分布式锁 | 调用方法 | 作用 |
|---------|--------|------|---------|---------|---------|------|
| claimRetryTrigger | `ClaimFundFlowRetryJob` | **60s** | `claimFundRetryOn`(默认true) | 30s | `processBacklogExceptionForXbp` | 超5分钟积压**报警**（仅log.error） |
| claimRetryCountTrigger | `ClaimFundRetryCountJob` | **60s** | `claimFundRetryOn` | 30s | `processExceptionForXbp` | **补建XBP申请单** |
| claimXbpAgentAskTrigger | `ClaimFundXbpAgentAskJob` | **120s** | `xbpAgentOn`(默认false) | 2min | `processAgentCall` | 扫描待AI预审单并调Agent |

### 4.1 processExceptionForXbp — 补建 XBP 申请单
[core:代码分析 ClaimFundBizServiceImpl.java 452-479]
- 遍历 1..tableNum 张分表，查询 `flowId == XBP_WAITING` 的认领单（pageSize 100）。
- 对每条：查关联订单 → 调 `createFlow(pin, model)` 调用 XBP 创建申请单。
- 这是创建接口注释掉内联 createFlow 后的**异步补偿入口**。

### 4.2 processAgentCall — 扫描需调 Agent 的认款单
[core:代码分析 ClaimFundBizServiceImpl.java 531-583]
- 遍历分表，查询 `flowId == AGENT_STATUS_NEED_CALL`，抢锁后调 Agent（见 §3.2）。

### 4.3 processBacklogExceptionForXbp — 超时积压报警
[core:代码分析 ClaimFundBizServiceImpl.java 484-526]
- 遍历分表，查询 flowId ∈ {XBP_WAITING, AGENT_STATUS_CALLING, AGENT_STATUS_NEED_CALL}。
- 筛选 `gmtCreated` 早于「当前时间 -5 分钟」的单据；存在则记录 error 日志报警（仅报警，不处理）。

---

## 5. XBP 审批回调（ClaimXbpApiCallBackService）
[core:代码分析 ClaimXbpApiCallBackService.java 67-178]

> 线上入口 HTTP GET `/api/xbp/callback`（param 绑定），或 admin 后门 `/api/xbp/admin/callback`（md5(ticketId+yyyyMMddHHmm) 校验、强制 status=PASS）。[core:代码分析 XbpCalBackController]

### 5.1 参数校验
- param 非空、`ticketId` 非空（Preconditions）。[ClaimXbpApiCallBackService.java 174-178]

### 5.2 主流程（逐条分支）
```
1. xbpClientRpc.queryFlow(ticketId) 查 XBP 流程详情；data 为空 → FAIL+SYSTEM_EXCEPTION
2. 从 applicationInfo 中过滤 itemName==APPLICANT 的项取 pin
   （认款人多为非 erp 用户，故用 pin 作埋点传 XBP）
3. 查认领单 claimFundModel；为空 → FAIL+INCOMPLETE
4. 查流程节点 PENDING_REVIEW；为空 → FAIL+INCOMPLETE
5. 幂等：flowResult 已是 认款资料审核已通过/认款审核未通过 → 直接 SUCCESS（已审批）
6. XBP status == ONGOING（进行中）→ SUCCESS + ONGOING msg（不处理）
7. XBP status == WITHDRAW（撤回）→ SUCCESS + WITHDRAW msg（不处理）
8. status == REJECT（驳回）：
     - convertApprovalModify 置驳回态
     - 从 applicationFlow 中取驳回审批人的 opinion 作驳回原因
     - modify(model)；失败 → FAIL+SYSTEM_EXCEPTION；成功 → 返回
9. 审批通过：
     - 查关联订单挂到 model
     - convertApprovalModify 置审批成功态 → modify(model)；失败 → FAIL
     - remittanceEventMqProducer.sendMessage 发 MQ 通知备查系统创建认款申请单
       （一致性策略：先发消息后更新）
     - modifyByCheck(model, REVIEW_APPROVED) 推进流程节点到「核实收款信息」
```

### 5.3 重试机制
- 回调异常时返回 `FAIL`（非 0），代码注释明确：**返回非 0 成功会触发 XBP 重试**。[core:代码分析 ClaimXbpApiCallBackService.java 167-171]
- 幂等保障：步骤 5 检查 flowResult 已审批则直接返回 SUCCESS，防重复处理。

---

## 6. 回执消费（MQ 消费）

### 6.1 kaApplyResultConsume — KA 系统审核结果消费
[core:代码分析 ClaimFundBizServiceImpl.java 209-280]
```
1. dataSource != ClaimConstants.DATA_SOURCE → 直接返回（来源过滤）
2. status 空 / applyNo 空 / applyNo 按"-"拆分 size≤1 → 返回（脏数据过滤）
3. applyNo = split[0]，pin = split[1]
4. 查认领单；不存在 → 返回
5. operatorStatus == COMPLETE（已完成）→ 返回（幂等）
6. 查 REVIEW_APPROVED（核实收款）节点流程单；空 → 记 error 返回
7. flowResult 已是 认款款项核实成功 → 返回（已处理）
8. 构建审批信息 + modify(model) 更新单与流程
9. status 不在 KaApplyStatusEnum.getSuccessList() → 返回
10. 成功 → modifyByCheck(model, CLAIM_SUCESS) 推进到终态节点（第四节点）
```
- 注释："前三节点流程点一致，取(0)即可"——此为**查询侧取值便利**（前三节点 flowId 一致故取索引0），非存储模型；每订单实际固定 4 条流程记录（见 §14）。[ClaimFundBizServiceImpl.java 253-254]
- **外部码→flowResult 映射**（`CalimFundConvert·convertApprovalFlow 517-567`）：REVIEW_APPROVED 节点按 KA 状态——`getSuccessList`→认款款项核实成功(7)、`getRejectList`→认款款项核实失败(8)、MANUAL_PROCESSING(6)→等待人工审核(10)；CLAIM_SUCESS 节点按 sendDeal——0000→认款成功(12)、0001/0002→认款失败(13)。
- 异常时抛 RuntimeException（触发 MQ 重试）。[ClaimFundBizServiceImpl.java 276-279]

### 6.2 sendDealConsume — 备查系统处理结果消费
[core:代码分析 ClaimFundBizServiceImpl.java 282-359]
```
1. orderId/pin 空、claId 空、dealCode 空 → 返回（必填校验）
2. 按 pin+orderId+「认款专员处理中」desc+CLAIM_SUCESS 节点查流程单
3. 流程单为空 → buildReverseProcess(claId,pin,orderId) 反向构建 → 返回
4. 取流程单(0) → claimFundId → 查认领单；不存在 → 返回
5. 查 CLAIM_SUCESS + orderId 节点流程单；空 → 记 error 返回
6. 构建流程/审批/认款单（审批人=ClaimConstants.SYSTEM），model.collectId = claId
7. **整批核实闸**：convertSendDealModify 先判该批次下**所有订单**是否都已非 PROGRESS——全核实才按 dealCode 落终态（CLAIM_FUND_END+COMPLETE），否则原样返回不落终态 [CalimFundConvert·convertSendDealModify 469-503]
8. modifyByOrderId(model) 按订单维度更新
```

### 6.3 buildReverseProcess — send 早于 ka 的乱序补偿
[core:代码分析 ClaimFundBizServiceImpl.java 361-412]
```
- 按 pin+orderId 查订单 → claimFundIds → 反查认领单 → 过滤 PROGRESS（进行中）
- 查流程单，过滤：flowNode==REVIEW_APPROVED && orderId 匹配
  && flowResult ∈ {认款款项核实中, 等待人工审核}
- 命中且 size==1 → 抛 RuntimeException 进入重试
  （"send 异步先于 ka 流程，已存在审批流程无法反向处理，等待 ka 处理后再处理"）
- 否则记 error：该认领单流程异常
```
业务含义：备查回执（send）可能先于 KA 审核结果到达，此时不可反向处理，抛异常等 MQ 重试，依赖 KA 流程先落地。

---

## 7. 数据持久化与事务（ClaimFundBizServiceImpl）

| 方法 | 事务内操作 | 用途 |
|------|-----------|------|
| create | insert 主单 + insertBatch 订单 + insertBatch 流程 | 创建认领单（三表一致） |
| modify | modify 主单 + modify 流程 | 更新状态与 flowId |
| modifyByCheck | 仅 modify 流程（带 flowNode） | 推进流程节点 |
| modifyByOrderId | modify 主单 + modifyByOrderId 流程 | 按订单维度更新 |

[core:代码分析 ClaimFundBizServiceImpl.java 104-207, 740-772]
- 均用 `TransactionTemplate` 包裹；失败 `setRollbackOnly` 并抛 RuntimeException（不吞异常）。
- 分表索引由 `TableUtil.getTableIndexFull(pin)` 按 pin 计算。[ClaimFundBizServiceImpl.java 109]

### createFlow — 调用 XBP 创建申请单
[core:代码分析 ClaimFundBizServiceImpl.java 426-447]
```
1. getClaimXbpConfig()：解析 metaData.getClaimXbpConfig()（DUCC）→ ClaimXbpConfigDTO，解析失败抛异常
2. CalimFundConvert.convertXbpParam(pin, model, config) 组装 XBP 参数
3. xbpClientRpc.createXbp(param) → 返回 ticketId
4. modify 回写认领单/流程上的 xbpId（flowId 从状态标记变为真实单号）
```

---

## 8. Agent 智能预审参数初始化（initAgentModel）
[core:代码分析 ClaimFundBizServiceImpl.java 671-728]

构建 `ClaimFundAgentAskModel`，逐字段映射 + 多源查询，**任一环节失败置 initDone=FALSE 终止 AI 审核**（兜底进 XBP）：

| Agent 字段 | 来源 |
|-----------|------|
| remittanceCompany | claimFundModel.remittanceCompany |
| remittanceAmount | claimFundModel.totalAmount（金额转字符串） |
| beneficiaryAccount | claimFundModel.transferAccount |
| orderPin | claimFundModel.pin |
| proxyPaymentUrl | claimFundModel.voucherImgList（凭证图片） |
| orderType + 主体信息 | 查用户信息：bPin → "企业"+企业主体名；cPin → "个人"+实名姓名 |
| backupRemittanceAmount / backupRemittanceCompany | 备查系统 queryCollectFundInfo(collectId) 的金额/汇款人 |

失败终止条件（任一）：查用户信息失败/为空；bPin 但企业主体 NAME 缺失；cPin 但未实名认证（authConfirm≠true）或姓名为空；备查信息查询失败/为空；备查金额或汇款人为空。

调用：`buildAgentRequestDTO` 用 `metaData.getAgentConfigSet().get(0)`（agentToken/proxyErp/agentId/workFlowId/最大轮询时间/轮询间隔），经 `agentRpc.askAndPollingWorkFlowResponse` 同步轮询。[ClaimFundBizServiceImpl.java 612-665]

---

## 9. RPC 依赖

| 依赖系统 | 接口/方法 | 同步/异步 | 说明 |
|---------|----------|----------|------|
| XBP（审批平台） | IXbpClientRpc.createXbp / queryFlow / searchByPin | 同步 | 基于 XbpClient SDK 的 TicketService |
| 备查系统（查询） | ICollectImportRpc.queryCollectFundInfo → CollectImportService.collectsQuery | 同步 | 查备查资金信息（金额/汇款人） |
| 备查系统（创建） | ICollectImportServiceRpc.importCollect | — | **当前空实现**（方法体注释），返回 SUCCESS |
| 用户中心 | IUserResourceRpc.queryUserInfo / queryBPinUserInfo / getUserAuthInfo | 同步 | 判 bPin/cPin、查企业主体、查实名 |
| Agent（AI工作流） | IAgentRpc.askAndPollingWorkFlowResponse | 同步轮询 | 智能预审 |
| 备查系统（MQ） | remittanceEventMqProducer.sendMessage | 异步 | XBP 通过后通知创建认款申请单 |

### XBP 客户端实现（XbpClientRpcImpl）
[core:代码分析 XbpClientRpcImpl.java 34-153]
- `createXbp`：解析 xbpJsonConfig → CreateParam，构建 XbpClient(apiUser, apiSign, env) → TicketService.create → ticketId；异常抛 RuntimeException。
- `queryFlow`：TicketService.get(flowId) → Ticket → 转 XbpClientTicketDTO；异常 buildFail。
- `searchByPin`：TicketService.search(username, [processId], limit)。
- 环境 `buildXbpEnv`：TEST / PRE / PRO，默认 TEST。[XbpClientRpcImpl.java 92-101]
- 连接配置 `@LafValue("xbpConfig")`（DUCC/Laf 动态配置，含 xbpApiUser/xbpApiSign/env）。[XbpClientRpcImpl.java 43-44]

### 备查查询防腐层（CollectImportRpcImpl）
[core:代码分析 CollectImportRpcImpl.java 42-73]
- `queryCollectFundInfo`：调 `collectImportService.collectsQuery`，捕获 `Throwable` 兜底为 `SYSTEM_RPC` 错误码。
- 出参 QueryCollectResponseDTO 关键字段：amount（金额）、amountUser（汇款人/付款方）。[ClaimFundBizServiceImpl.java 716-723]

### 备查创建（CollectImportServiceRpcImpl）— 当前空实现
[core:代码分析 CollectImportServiceRpcImpl.java 24-45]
- `importCollect` 方法体全部注释，当前直接返回 SUCCESS。常量 `XBP_SUCCESS = 0`。
- ⚠️ 备查申请单的实际创建当前由 §5.2 步骤 9 的 MQ（remittanceEventMqProducer）驱动，**不经此 RPC**。

---

## 10. 状态机与枚举

### 10.1 流程节点 ClaimFundFlowEnum（认款单流程，4 节点）
[core:代码分析 ClaimFundFlowEnum.java 6-26]

| 枚举 | text | 阶段含义 |
|------|------|---------|
| CLAIM_COMMIT | 提交认款信息 | 前台调用后更新状态 |
| PENDING_REVIEW | 审核认款信息 | 已创建 XBP，未接收审核结果 |
| REVIEW_APPROVED | 核实收款信息 | XBP 审核成功，进入核款 |
| CLAIM_SUCESS | 认款成功 | 终态（注释写"xbp审核失败"系笔误，实为认款成功终态） |

节点推进路径：CLAIM_COMMIT → PENDING_REVIEW →（XBP 通过）REVIEW_APPROVED →（核款回执）CLAIM_SUCESS。

### 10.2 流程状态 ClaimFunFlowStatusEnum（flowResult 取值，code-desc）
[core:代码分析 ClaimFunFlowStatusEnum.java 8-21]

| code | desc | 出现环节 |
|------|------|---------|
| 1 | 进行中 | PROGRESS |
| 2 | 提交认款信息 | 创建 |
| 3 | 认款资料待审核 | XBP 待审 |
| 4 | 认款资料审核已通过 | XBP 通过 |
| 5 | 认款审核未通过 | XBP 驳回 |
| 6 | 认款款项核实中 | 核款进行 |
| 7 | 认款款项核实成功 | 核款成功 |
| 8 | 认款款项核实失败 | 核款失败 |
| 9 | 认款专员处理中 | 专员介入 |
| 10 | 等待人工审核 | 转人工 |
| 12 | 认款成功 | 终态 |
| 13 | 认款失败 | 终态 |
| 14 | 部分认款成功 | 终态（部分） |

> 注意：code 缺 11；提供 getByCode/getByDesc/getAllOptions（下拉用）。

### 10.3 认款单状态 ClaimFundStatusEnum（含终态标记）
[core:代码分析 ClaimFundStatusEnum.java 6-41]

| 枚举 | isFinalState | text |
|------|-------------|------|
| PENDING_REVIEW | false | 已申请待审核 |
| UNDER_REVIEW | false | 审核中 |
| REVIEW_APPROVED | false | 审核通过 |
| REVIEW_REJECTED | **true** | 审核驳回（终态） |
| FUND_CLAIMING | false | 认款中 |
| FUND_ICLAIM_SUCCESS | **true** | 认款成功（终态） |
| FUND_CLAIM_FAILED | **true** | 认款失败（终态） |
| CLAIM_FUND_END | **true** | 认款单已结束（终态） |

终态共 4 个：审核驳回 / 认款成功 / 认款失败 / 认款单已结束。

### 10.4 流程结果 ClaimFunFlowResultEnum
[core:代码分析 ClaimFunFlowResultEnum.java 3-11]

| 枚举 | isFinalState 字段值 | text |
|------|-------------------|------|
| PROGRESS | progress | 进行中 |
| XBP_SUCCESS | success | 审批完成 |
| XBP_REJECT | reject | 审批驳回 |
| VERIFIED | reject | 已核实 |
| VERIFIED_REJECT | reject | 驳回 |

> ⚠️ 代码瑕疵：VERIFIED 的 isFinalState 字段被赋值 "reject"（疑似复制错误），PRD/产研讨论时需留意。

### 10.5 结果码 ClaimFundResultCodeEnum
[core:代码分析 ClaimFundResultCodeEnum.java 3-15]

| code | 枚举 | text |
|------|------|------|
| 0 | SUCCESS | 成功 |
| -3 | INCOMPLETE | 数据不完整 |
| -2 | INVALID | 参数无效 |
| -1 | FAIL | 失败 |
| 1 | ACCEPTED | 受理成功 |
| 999 | SYSTEM_EXCEPTION | 服务内部异常 |
| 888 | SYSTEM_DEGRADATION | 服务降级 |
| 777 | REPEAT | 重复操作 |
| 777 | LIMIT_ENTRIES | 服务端限制条数20 |
| 777 | PARAMETER_ERROR | 参数异常 |
| 777 | PRESENCE_GREATER_ONE | 存在大于1条在途订单 |

> 注意：code=777 被多个语义复用，调用端需结合 text 区分。

### 10.6 OperatorStatusEnum（认领单操作态）
[core:代码分析 ClaimFundBizServiceImpl.java 238/383, CreateClaimFundService.java 131]
- `PROGRESS`（进行中）、`COMPLETE`（已完成），通过 `isFinalState()` 取值参与过滤；用于幂等判断与查询过滤（只取进行中单）。

### 10.7 XbpStatusEnum（XBP 回调状态，回调内分支用）
[core:代码分析 ClaimXbpApiCallBackService.java 108-127]
- ONGOING（进行中，不处理）、WITHDRAW（撤回，不处理）、REJECT（驳回）、其余视为审批通过。

### 10.8 KaApplyStatusEnum（KA 审核状态，8值 + 3分组）
[core:代码分析 KaApplyStatusEnum]
- UNPROCESSED(0)｜SUCCESS(1)｜FAILED(2)｜PROCESSING(3)｜REJECTED(4)｜CLAIMING(5)｜MANUAL_PROCESSING(6)｜CANCELLED(7)。
- `getSuccessList()` = {1,3,5}（SUCCESS/PROCESSING/CLAIMING）→ 视为款项核实成功。
- `getRejectList()` = {0,2,4,7}（UNPROCESSED/FAILED/REJECTED/CANCELLED）→ 视为失败。
- `getIntermediateList()` = {6,5,0,3}。
- MANUAL_PROCESSING(6) 单独映射 → WAIT_FOR_MANUAL_REVIEW(10)。

### 10.9 SendDealCodeEnum（备查处理码，3值）
[core:代码分析 SendDealCodeEnum]
- DEAL_SUCCESS("0000") 成功｜REJECT_STATUS("0001") 驳回｜INVALID_STATUS("0002") 无效。

---

## 11. 查询接口

### 11.1 queryClaimFundDetail
[core:代码分析 QueryClaimFundDetailService.java 42-75]
- 入参支持两种：传 orderId → 先按 pin+orderId 查关联订单取 claimFundId 再查主单；否则按 pin+claimFundId 直查。
- 组装：主单 + 关联订单列表 + 流程列表 → ClaimFundQueryResult。
- 异常兜底返回 SYSTEM_EXCEPTION；主单为空返回 SUCCESS+null（非错误）。

### 11.2 queryOrderClaimFund
[core:代码分析 QueryOrderClaimFundService.java 42-70]
- 按 pin + orderIdList 查关联订单 → 按 claimFundId 分组 → 查主单并**过滤仅 PROGRESS（进行中）** → 查流程 → 组装 OrderClaimFundQueryResult。
- 业务含义：订单维度只返回进行中的认领单。

---

## 12. 幂等机制汇总

| 层级 | 机制 | 实现 |
|------|------|------|
| 请求级 | RequestIdempotentDO 防重 | requestIdempotentManager.checkRepeat → 命中返回 REPEAT(777) |
| 业务级 | 同组订单进行中单唯一 | checkRepeat(param)：命中进行中单返回其 ID；>1 抛 PRESENCE_GREATER_ONE |
| XBP 回调 | 已审批检测 | flowResult 已是审核通过/未通过 → 直接 SUCCESS |
| KA 回执 | 已完成/已成功检测 | operatorStatus==COMPLETE 或 flowResult==核实成功 → 返回 |

[core:代码分析 CreateClaimFundService.java 82-140 / ClaimXbpApiCallBackService.java 101-106 / ClaimFundBizServiceImpl.java 238-258]

---

## 13. 配置开关（DUCC / Laf）

| 配置项 | 来源 | 作用 |
|--------|------|------|
| metaData.isXbpAgentOn() | MetaData | Agent 智能预审总开关，**默认 false**；决定初始 flowId 走 NEED_CALL 还是 XBP_WAITING（默认 false 时直接 XBP_WAITING、初始flowId=0） |
| metaData.isClaimFundRetryOn() | @LafValue("claimFundRetryOn")，**默认 true** | 同时管控 `ClaimFundFlowRetryJob` 与 `ClaimFundRetryCountJob`；关闭后停"补建XBP"与"积压报警"两个任务（直接return） |
| metaData.getAgentConfigSet() | MetaData | Agent 配置集（token/erp/agentId/workFlowId/轮询参数，maxPollingTime 默认10000/pollingInterval 默认1000）；空则跳过 Agent |
| metaData.getClaimXbpConfig() | MetaData | XBP 单模板配置（ClaimXbpConfigDTO） |
| metaData.getMarkEnv() | MetaData | 环境标记，flowId 加前缀实现预发/线上隔离 |
| xbpConfig | @LafValue("xbpConfig") | XBP 连接配置（apiUser/apiSign/env） |
| ${table.nums} | @Value | 分表数量，扫描任务遍历范围 |

[core:代码分析 ClaimFundBizServiceImpl.java 88-101,438-447,600 / XbpClientRpcImpl.java 43-44 / ClaimFundHelper.java 17-21]

---

## 14. 数据模型

| 表 | 用途 | 关系 |
|------|------|------|
| claim_fund | 认领主单 | 1 |
| claim_fund_order | 关联订单 | N（1 单关联 ≤20 订单） |
| claim_fund_flow | 流程记录（按节点） | N（每订单固定 4 条：CLAIM_COMMIT/PENDING_REVIEW/REVIEW_APPROVED/CLAIM_SUCESS，N 订单=4N 行） |

- 初始 flowResult：CLAIM_COMMIT→SUBMIT_RECOGNITION_INFO(2)、PENDING_REVIEW→RECOGNITION_INFO_PENDING_REVIEW(3)、REVIEW_APPROVED/CLAIM_SUCESS→PROGRESS(1)。[core:代码分析 CalimFundConvert·convertFlowList 96-132]

- 分片键统一为 `pin`，分表索引 `TableUtil.getTableIndexFull(pin)`；分表数由 `${table.nums}` 控制，扫描索引格式 `%04d`。[core:代码分析 ClaimFundBizServiceImpl.java 109,454,487]
- ClaimFundModel 关键字段：pin、claimFundId、totalAmount（认款总额）、remittanceCompany（汇款单位）、remittanceTime（汇款时间）、transferAccount（收款账户）、voucherImgList（凭证图片）、collectId（备查批次 claId）、operatorStatus（操作态）、flowId（状态标记/XBP单号）、extendMap（扩展，含 Agent 结果）。[core:代码分析 ClaimFundBizServiceImpl.java 671-727 / 350]

---

## 15. 关键 MQ

| MQ | 方向 | 触发点 | 处理 |
|----|------|--------|------|
| remittanceEventMqProducer | 发送 | XBP 审批通过后 | 通知备查系统创建认款申请单（先发消息后更新，保一致性） |
| KaApplyResultMsg | 消费 | KA 系统审核结果 | kaApplyResultConsume → 推进至 CLAIM_SUCESS |
| SendDealResultMsg | 消费 | 备查系统处理结果 | sendDealConsume → modifyByOrderId；乱序则反向补偿/重试 |

[core:代码分析 ClaimXbpApiCallBackService.java 160-165 / ClaimFundBizServiceImpl.java 209-359]

### 15.1 Topic 配置项 [core:代码分析 jmq.properties 70-82 / spring-config-mq.xml / spring-config-card-mq.xml]

| 配置项 | topic 值 | 方向 | Handler | transport |
|--------|---------|------|---------|-----------|
| `kaapply.result.topic` | `kaApplyResult` | 消费 | `MqKaApplyResultHandler` | jmq4Transport |
| `send.deal.result.topic` | `sendDealResult` | 消费 | `MqSendDealHandler` | jmq.transport |
| `send.deal.result.topic` | `sendDealResult` | 消费 | `MqSendDealResultHandler` | jmq.refund.transport(card库) |
| `remittance.topic` | `remittance` | 生产 | `RemittanceEventMqProducer` | jmq4 |

> ⚠️ **`sendDealResult` 同一 topic 挂两个消费者**（`MqSendDealHandler` 走 jmq.transport、`MqSendDealResultHandler` 走 card 库 jmq.refund.transport），二者 handler 逻辑相同都调 `sendDealConsume`，**潜在重复消费**。[core:代码分析 spring-config-mq.xml 96-98 / spring-config-card-mq.xml 14-18]

### 15.2 remittance MQ 报文字段构成 [core:代码分析 MqConverterUtils·buildRemittanceConvert 65-99]

XBP 审批 PASS 后发出 `RemittanceMsg`：dataSource=15、remittanceAmount=totalAmount、applyNo=`claimFundId-pin`、orders(orderNo/pin/orderAmount)、createPin/pin、remittanceCompany、remittanceTime、claId=collectId、balanceProcessing=3、applyYn=1、remittancePurposes=1、remittanceRule=1、checkRule=2。业务键(topic key)=claimFundId。

---

## 16. 与旧 Core 的差异修正（验证记录）

1. **createFlow 不在创建接口内联**：旧 Core 描述"createClaimFund → 提交XBP审批"，实际该内联调用已注释，改为定时任务 processExceptionForXbp 扫 XBP_WAITING 异步补建。[CreateClaimFundService.java 106-110]
2. **新增 Agent 智能预审环节**：旧 Core 的 ClaimFundXbpAgentAskJob 实为 processAgentCall + agentCallAndSaveResult，含 NEED_CALL/CALLING/WAITING 状态机与失败回退重试，旧 Core 未展开。[ClaimFundBizServiceImpl.java 531-651]
3. **分表数非固定 200**：旧 Core 写"200 分表"，代码实际由 `${table.nums}` 配置驱动，分表索引 4 位（%04d）。[ClaimFundBizServiceImpl.java 454,487]
4. **备查创建 RPC 为空实现**：CollectImportServiceRpcImpl.importCollect 当前注释为空，备查申请单创建实际经 MQ 驱动。[CollectImportServiceRpcImpl.java 28-36]
5. **状态枚举以代码为准**：旧 Core 的状态流转为概括描述，实际终态/节点见 §10（ClaimFundFlowEnum 4 节点 + ClaimFundStatusEnum 4 终态 + ClaimFunFlowStatusEnum 13 状态码）。

> ⚠️ 待产研讨论项：(a) ClaimFunFlowResultEnum.VERIFIED 的 isFinalState="reject" 疑似复制错误；(b) ClaimFundFlowEnum.CLAIM_SUCESS 注释"xbp审核失败"与实际"认款成功"不符；(c) ClaimFundResultCodeEnum code=777 多义复用。三者均为代码层瑕疵，不影响 PRD 业务结论，但产研需确认。
