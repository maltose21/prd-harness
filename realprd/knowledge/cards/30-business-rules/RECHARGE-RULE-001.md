---
schema_version: 1
id: RECHARGE-RULE-001
type: business-rule
title: recharge · 1. 对外接口与入口
domain: recharge
tags:
- '1.'
- 对外接口与入口
- recharge
- recharge:1. 对外接口与入口
summary: 1. 对外接口与入口 充值下单统一入口为虚拟卡充值提交服务，按"卡类型 + 方法名"路由到策略类执行。 [core:代码分析 SubmitVirtualCardRechargeService.java doBusiness]
  - 入口方法名常量： API METHOD SUBMIT RECHARGE VIRTUAL…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#1. 对外接口与入口
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:1. 对外接口与入口
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 6
  legacy_end_line: 43
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 1. 对外接口与入口
  conclusion: 1. 对外接口与入口 充值下单统一入口为虚拟卡充值提交服务，按"卡类型 + 方法名"路由到策略类执行。 [core:代码分析 SubmitVirtualCardRechargeService.java doBusiness]
    - 入口方法名常量： API METHOD SUBMIT RECHARGE VIRTUAL…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 1. 对外接口与入口

## 定义
1. 对外接口与入口 充值下单统一入口为虚拟卡充值提交服务，按"卡类型 + 方法名"路由到策略类执行。 [core:代码分析 SubmitVirtualCardRechargeService.java doBusiness] - 入口方法名常量： API METHOD SUBMIT RECHARGE VIRTUAL…

## 结构
#### 1. 对外接口与入口

充值下单统一入口为虚拟卡充值提交服务，按"卡类型 + 方法名"路由到策略类执行。`[core:代码分析 SubmitVirtualCardRechargeService.java doBusiness]`

- 入口方法名常量：`API_METHOD_SUBMIT_RECHARGE_VIRTUAL_CARD`，卡类型固定 `Constants.GIFT_CARD`，组合成策略名 `getStrategyName(GIFT_CARD, methodName)`。`[core:代码分析 SubmitVirtualCardRechargeService.java getMethodName/doBusiness 37]`
- 降级判断：若 `checkStrategy(strategyName)` 不可用，直接返回 `SYSTEM_DEGRADATION`（系统降级），不再执行业务。`[core:代码分析 SubmitVirtualCardRechargeService.java doBusiness 38-44]`
- 策略执行结果映射：`strategyResult.isSuccess()` → `result.setFinish(true)`；失败 → 拼接 errMsg、`finish=false`、`code=FAIL`，但若 `strategyResult.getData()` 非空仍回填 data（保留中间状态信息）。`[core:代码分析 SubmitVirtualCardRechargeService.java doBusiness 53-65]`

##### 1.1 同域其他对外接口（查询/转充）

充值域对外门面 `MyVirtualCardService`（Color 网关同名镜像 `MyVirtualCardApiService`）除 `submitRecharge` 外还提供：`[core:代码分析 MyVirtualCardService.java]`

| JSF 方法 | 入参 | 出参 | 业务含义 |
|---|---|---|---|
| queryVirtualCardRechargeInfo | RechargeInfoGroupQueryParam | Result<List<RechargeInfoVo>> | 查询充值档位信息：按卡类型并行分发多策略 → 档位过滤（calVersion）→ 拼充值链接（fillRechargeUrl） `[core:代码分析 QueryVirtualCardRechargeInfoService.java 55]` |
| queryRechargeOrder | QueryRechargeOrderParam | Result<RechargeOrderInfo> | 查单笔充值订单（pin+uuid / orderId 维度） |
| queryRechargeOrderForType | QueryRechargeOrderForTypeParam | Result<RechargeOrderForTypeResult> | 按类型查充值订单 |
| applyTransferRecharge | ApplyTransferRechargeParam | Result<ApplyTransferRechargeResult> | 膨胀金升级转充申请（入口在同包 ApplyTransferRechargeStrategy，膨胀金转礼品卡走此入口，非 submitRecharge 主入口） |
| queryRechargeInfoByVendor | RechargeInfoGroupQueryParam | Result<List<RechargeInfoVo>> | 按商家维度查充值档位 |

##### 1.1a 充值活动查询风控并行化（2026-11 重构）

风控由"活动查询完成后串行执行"重构为三模式编排器，主链路（queryVirtualCardRechargeInfo 走 QueryGiftCardRechargeInfoStrategy）：开卡查询后提交并行风控 → 活动查询 → 汇合取风控结果；按商家维度链路（ByVendorStrategy）仍走串行兼容入口。`[core:代码分析 2026-11 RechargeRiskHelper.java:82/123/155/173; QueryGiftCardRechargeInfoStrategy.java:375-392]`

- 模式判定优先级：extMap 功能标 rechargeInfoEscapeRiskControl=true 完全跳过 > 全局 queryCSKPromotionRiskSwitch=false 跳过 > 并行判定（请求功能标 rechargeInfoParallelRiskControl=true 或全局 queryRechargeInfoParallelRiskSwitch=true）。`[core:代码分析 2026-11 RechargeRiskHelper.java:199-231; ExpKeyConstants.java:113-114]`
- 并行模式风控参数故意不含 price/riskScene/sceneTag（不依赖未返回的活动信息，可在活动查询前发起）；riskScene 改由查询入参 activityType 正向解析（活动反向索引降为串行模式兜底）。`[core:代码分析 2026-11 RechargeRiskHelper.java:226-254]`
- 抹赠金触发条件不变：风控明确返回拒绝（finish 且 data=FALSE）才抹；所有异常/取消/中断 fail-open 不抹。`[core:代码分析 2026-11 RechargeRiskHelper.java:356-358]`
- 推荐场景配置 parallelRechargeRiskControl=true 时自动注入并行功能标（月卡/购物卡档位查询链路可串转并）。`[core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:1683-1691]`
- 风控抹赠金机制完整口径见 shop-display.md §17.4。

##### 1.1b V2 档位查询失败处理加固（2026-11）

queryGiftCardRechargeInfoV2（开关 isQueryRechargeInfoSwitchToV2 走的 V2 查询）异常捕获从 Exception 扩为 Throwable（Error 级也兜住）并补线程中断恢复；失败仍统一按 SYSTEM_RPC 返回，不把下游未知状态包装为成功。失败时下游链路统一降级为"查询失败→按无膨胀金可升级处理"（转赠链路 A 消费场景，详见 transfer-gift.md §2）。V1 queryGiftCardRechargeInfo 仍为 catch Exception，加固仅限 V2。`[core:代码分析 2026-11 MyGiftCardServiceRpcImpl.java:653-676]`

**2026-11 同步的其他充值域事实归属指引**：E卡即买即用 V20 强制接管与决策链、档位计算 V19/V21-V24 版本族、动态档位字段（type=4/5、上浮比例、实名策略、人群池）、人群池查询防腐层、促销查询全量 rule 透传、订单列表卡推荐策略、跨分堆择一、doDecideCalMode 双路径、月卡代我充背包式分配——主责 recommendation.md / meal-card.md，此处不重复展开。`[core:代码分析 2026-11 详见 docs/sync-core-report-2026-11-03.md recharge.4-9/漏检]`

**⚠️ 待核实矛盾（2026-11 核查发现）**：E卡促销 rule 的 rate 字段单位两处注释互相矛盾——QueryGiftCardPromotionInfoStrategy:243-244 注释称"rate 已是真实小数如 0.05"，而 EcardJmjyV20Service/JmjyUpliftConstants 注释与实现按百分数（5=5%）÷100 计算。实现以百分数口径为准（V20 除以 100），promotion 侧注释疑过期，待与 promotion 侧核实。`[core:代码分析 2026-11 QueryGiftCardPromotionInfoStrategy.java:243-244; EcardJmjyV20Service.java]`

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#1. 对外接口与入口` |
