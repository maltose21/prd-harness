---
schema_version: 1
id: GLOBAL-INT-001
type: integration
title: global · 外部系统依赖
domain: global
tags:
- 外部系统依赖
- global
- global:外部系统依赖
summary: 外部系统依赖 卡中台共依赖 19 个外部系统 （2026-11 新增人群平台后口径，原 18 个）、约 30+ JSF 消费者接口（业务域归并口径）。所有 JSF Consumer 均配置双机房主备容灾（例外：人群平台单个同步消费者，见下表注）。完整接口清单见
  code-context/dev-docs/08-外部系…
confidence: tentative
source_refs:
- knowledge/core/global.md#外部系统依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: global:外部系统依赖
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 181
  legacy_end_line: 222
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# global · 外部系统依赖

## 定义
外部系统依赖 卡中台共依赖 19 个外部系统 （2026-11 新增人群平台后口径，原 18 个）、约 30+ JSF 消费者接口（业务域归并口径）。所有 JSF Consumer 均配置双机房主备容灾（例外：人群平台单个同步消费者，见下表注）。完整接口清单见 code-context/dev-docs/08-外部系…

## 结构
#### 外部系统依赖

> 卡中台共依赖 **19 个外部系统**（2026-11 新增人群平台后口径，原 18 个）、约 30+ JSF 消费者接口（业务域归并口径）。所有 JSF Consumer 均配置双机房主备容灾（例外：人群平台单个同步消费者，见下表注）。完整接口清单见 `code-context/dev-docs/08-外部系统依赖.md`。[来源:研发文档 08-外部系统依赖.md + core:代码分析 2026-11]
>
> **代码严格计数口径（防低估链路）**：`spring-config-jsf.xml`（唯一 JSF Consumer 声明处）去重后 = **41 个外部 Consumer 接口**（2026-11 由 40→41，唯一增量为人群平台 RuleMatchService），分布在 **24 个独立外部 SDK 根命名空间**（新增 com.jd.label.match 家族）。RpcImpl 防腐类 **23 个**（本次 +1 RuleMatchServiceRpcImpl；⚠️ 此前文档写 20 与代码实测不符，20→22 的漂移发生在本次 diff 之前，文档计数与代码实测存在偏差，以代码实测为准）。"19 个"是业务域视角把同家族多命名空间合表所得（如 giftcard 家族代码里是 3 个独立命名空间 `com.jd.giftcardsoa`/`com.jd.giftcard.soa.promotion`/`com.jd.giftcard.soa.purchase`；红包家族 4 个 `myhongbao`/`hongbao.trade`/`hongbaocube`/`jdt.jdtx.vip.prize`；finance 2 个 asset.account/asset.bill）。两口径并存：业务分组便于阅读，代码计数防"只依赖19个下游"的链路遗漏。[core:代码分析 spring-config-jsf.xml · interface 去重 2026-11]

##### 资产核心系统

| 系统 | 关键接口 | 用途 | 交互方式 |
|------|----------|------|----------|
| 礼品卡系统（GiftCard SOA）| GiftCardService / GiftCardOrderService / MyGiftCardService / GiftCardQueryService / GiftCardPromotionService / IStorageRefundService | E卡/京品卡余额管理、下单、查询、绑码、退款转移查询 | JSF（双机房主备）|
| 红包系统（HongBao）| MyHongBaoQueryService / MyHongBaoBalanceService / HongBaoTradeService / HongBaoConsumeService / HongBaoSendService / HongBaoFindService | 红包查询/余额/试算/核销/冲正/转移/规则校验；2026-12 新增交易与发放两路按订单回滚 | JSF |
| 膨胀金/钱包（Shopping Wallet）| BenefitCenterWalletResource / MemberAssetResource / TransEcardResource | 膨胀金列表/统计/档位、转E卡资产查询 | JSF |
| 消费卡平台 CCP | CcpTradeService / CcpQueryService / CcpUserRelationService | 品牌卡（沃尔玛卡）使用/回滚/查询（已降级）| JSF + MQ（用户关系变更）|
| 资产账户系统（Finance Asset）| AssetEntityService / AssetAccountService / TradeAccountQueryService | 月卡账户管理、充值消费/回滚、余额成分（本金/赠金）| JSF |
| 饭卡/月卡系统（MealCard）| MealCardBizJsfService | 信用充值费用、月卡规则查询 | JSF |

##### 交易/流程系统

| 系统 | 关键接口 | 用途 | 交互方式 |
|------|----------|------|----------|
| 激励中台（SupermarketCard/JGame）| SupermarketCardRechargeService / SupermarketCardRechargeWriteService | 充值活动档位/列表查询、库存预占 | JSF + MQ（allocate.cancel/allocate.update）|
| 礼品卡购卡/充值（GiftCard Purchase）| PurchaseService / SafeCertificationService | 充值下单/反查/支付链接/回滚、实名认证、档位风控 | JSF |
| 礼品卡促销（GiftCard Promotion）| IPromotionService | 膨胀金↔礼品卡映射、营销活动信息 | JSF |
| 台账系统（OrderBank）| OrderQueryResource | 充值订单最终状态确认 | JSF（异步）|
| XBP 审批系统 | TicketService | 创建/查询/搜索审批工单（认款审核）| JSF |
| 备查系统（CollectLost）| CollectImportService | 资金核对、认领单管理 | JSF + MQ（remittance/send.deal.result）|

##### 用户/辅助系统

| 系统 | 关键接口 | 用途 | 交互方式 |
|------|----------|------|----------|
| 用户服务 | UserResource / UserForOrderExportService / B2bUserInfoQueryService | 实名认证、用户基本信息、B端用户信息 | JSF |
| 营销标签系统 | NewUserTagsExport.batchValidUser | 批量校验用户营销标签（如新人标）| JSF |
| CRM 会员系统 | MemberOpenCardService / CustomerReadService | 会员卡开通/查询、会员等级/客户信息 | JSF |
| AI 算法推理平台 | InferenceService.queryModelPredict | 算法模型预测（推荐充值金额）| JSF |
| 智能问答 AutoBots | AutoBotsService | AI问答请求/结果轮询/工作流 | JSF |
| 白条红包系统 | RedEnvelopeResource | 白条红包余额/列表/详情查询 | JSF |
| 人群平台（Label Match）| RuleMatchService.queryCrowdMatchInfo | 人群池匹配（2026-11 新增，接入推荐链路档位过滤）：入参 {pin, domain=9, sourceCode="63192", crowdPoolIdList(去重非空)}，下游 code=200 且 ruleResultMap 中 pass=1 才算命中，缺失/false/异常统一按未命中或 SYSTEM_RPC 失败返回。**未走双机房容灾**（单个同步消费者，由 service 线程池提交异步任务，timeout=0，生产 alias=label-match-service-rh）[core:代码分析 pom.xml:34-40, spring-config-jsf.xml:348-353, RuleMatchServiceRpcImpl.java:54-84 2026-11] |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#外部系统依赖` |
