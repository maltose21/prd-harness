---
schema_version: 1
id: CLAIMFUND-RULE-002
type: business-rule
title: claim-fund · 1. JSF / 对外接口
domain: claim-fund
tags:
- '1.'
- JSF
- 对外接口
- claim-fund
- claim-fund:1. JSF / 对外接口
summary: 1. JSF / 对外接口 接口： ClaimFundService ，实现 ClaimFundServiceImpl （ @Service("claimFundServiceImpl") ）。 [core:代码分析 ClaimFundService.java
  9-41 / ClaimFundServiceImpl.…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#1. JSF / 对外接口
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:1. JSF / 对外接口
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 20
  legacy_end_line: 37
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 1. JSF / 对外接口
  conclusion: 1. JSF / 对外接口 接口： ClaimFundService ，实现 ClaimFundServiceImpl （ @Service("claimFundServiceImpl") ）。 [core:代码分析
    ClaimFundService.java 9-41 / ClaimFundServiceImpl.…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 1. JSF / 对外接口

## 定义
1. JSF / 对外接口 接口： ClaimFundService ，实现 ClaimFundServiceImpl （ @Service("claimFundServiceImpl") ）。 [core:代码分析 ClaimFundService.java 9-41 / ClaimFundServiceImpl.…

## 结构
#### 1. JSF / 对外接口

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

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#1. JSF / 对外接口` |
