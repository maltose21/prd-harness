---
schema_version: 1
id: CLAIMFUND-RULE-003
type: business-rule
title: claim-fund · 2. 创建认领单（CreateClaim…
domain: claim-fund
tags:
- '2.'
- 创建认领单
- CreateClaimFundService
- claim-fund
- claim-fund:2. 创建认领单（CreateClaimFundService）
summary: 2. 创建认领单（CreateClaimFundService） 2.1 参数校验 checkParam [core:代码分析 CreateClaimFundService.java 62-77] 校验项 规则 失败码 --------
  ------ -------- param / pin / orderIdLis…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#2. 创建认领单（CreateClaimFundService）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:2. 创建认领单（CreateClaimFundService）
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 38
  legacy_end_line: 97
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2. 创建认领单（CreateClaimFundService）
  conclusion: 2. 创建认领单（CreateClaimFundService） 2.1 参数校验 checkParam [core:代码分析 CreateClaimFundService.java 62-77] 校验项 规则 失败码
    -------- ------ -------- param / pin / orderIdLis…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 2. 创建认领单（CreateClaim…

## 定义
2. 创建认领单（CreateClaimFundService） 2.1 参数校验 checkParam [core:代码分析 CreateClaimFundService.java 62-77] 校验项 规则 失败码 -------- ------ -------- param / pin / orderIdLis…

## 结构
#### 2. 创建认领单（CreateClaimFundService）

##### 2.1 参数校验 checkParam
[core:代码分析 CreateClaimFundService.java 62-77]

| 校验项 | 规则 | 失败码 |
|--------|------|--------|
| param / pin / orderIdList / remittanceCompany / remittanceTime | 均非空（Preconditions.checkNotNull） | INCOMPLETE(-3) 数据不完整 |
| remittanceTime | 必须能按 `yyyy-MM-dd HH:mm:ss` 解析 | PARAMETER_ERROR(777) 参数异常 |
| orderIdList | 非空且 size ≤ 20 | LIMIT_ENTRIES(777) 服务端限制条数20 |

业务含义：一次认领最多关联 **20 个订单**；汇款时间必须为标准日期时间格式；汇款单位/汇款时间为必填。

##### 2.2 主流程 doBusiness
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

##### 2.3 业务级幂等 checkRepeat（核心逻辑）
[core:代码分析 CreateClaimFundService.java 119-141]

逐条判断条件：
1. 用 `orderIdList` 查 `claimFundOrderManager.queryByOrderIdList(pin, orderIds)`；为空 → 返回 ""（无重复，可建单）。
2. 取出关联的 claimFundIds，查 `claimFundManager.queryByIdList`；为空 → 记录 error 日志并返回 ""（数据不一致，放行）。
3. 过滤 `operatorStatus == OperatorStatusEnum.PROGRESS`（进行中）的认领单。
4. 进行中列表为空 → 返回 ""（历史单已终态，可重新建单）。
5. 进行中列表 **> 1 条** → 抛异常 `PRESENCE_GREATER_ONE`（存在大于1条在途订单）。
6. 恰好 1 条 → 返回该进行中单的 claimFundId（幂等返回，不重复建单）。

业务规则：**同一组订单在「进行中」状态下只能存在一个认领单**；重复提交命中已有进行中单则原样返回其 ID。

##### 2.4 初始 flowId（状态标记）规则
[core:代码分析 ClaimFundHelper.java 17-21]

`getClaimFundInitFlowId(metaData)` 决定新建认领单的初始 `flowId`（此时 flowId 作"状态字段"用，非真实 XBP 单号）：

| 条件 | 初始 flowId 标记 | 含义 |
|------|----------------|------|
| `metaData.isXbpAgentOn() == TRUE` | markEnv + `AGENT_STATUS_NEED_CALL` | 需先走 Agent 智能预审 |
| 否则 | markEnv + `XBP_WAITING` | 直接等待 XBP 流程 |

markEnv 为环境标记（`EnvHelper.getAddEnvStr`），用于**预发/线上数据隔离**。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#2. 创建认领单（CreateClaimFundService）` |
