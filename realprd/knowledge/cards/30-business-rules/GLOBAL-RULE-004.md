---
schema_version: 1
id: GLOBAL-RULE-004
type: business-rule
title: global · 对外 JSF 接口总览
domain: global
tags:
- 对外
- JSF
- 接口总览
- global
- global:对外 JSF 接口总览
summary: 对外 JSF 接口总览 卡中台对外暴露 6 个 JSF 接口服务。所有接口 hessian 序列化，支持主备机房自动切换；读写分离接口提供 ${cmp.jsf.card.alias} （读）/ ${cmp.jsf.card.alias.write}
  （写）两组别名。[core:代码分析 VirtualCardServ…
confidence: tentative
source_refs:
- knowledge/core/global.md#对外 JSF 接口总览
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:对外 JSF 接口总览
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 101
  legacy_end_line: 180
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 对外 JSF 接口总览
  conclusion: 对外 JSF 接口总览 卡中台对外暴露 6 个 JSF 接口服务。所有接口 hessian 序列化，支持主备机房自动切换；读写分离接口提供 ${cmp.jsf.card.alias} （读）/ ${cmp.jsf.card.alias.write}
    （写）两组别名。[core:代码分析 VirtualCardServ…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 对外 JSF 接口总览

## 定义
对外 JSF 接口总览 卡中台对外暴露 6 个 JSF 接口服务。所有接口 hessian 序列化，支持主备机房自动切换；读写分离接口提供 ${cmp.jsf.card.alias} （读）/ ${cmp.jsf.card.alias.write} （写）两组别名。[core:代码分析 VirtualCardServ…

## 结构
#### 对外 JSF 接口总览

> 卡中台对外暴露 6 个 JSF 接口服务。所有接口 hessian 序列化，支持主备机房自动切换；读写分离接口提供 `${cmp.jsf.card.alias}`（读）/ `${cmp.jsf.card.alias.write}`（写）两组别名。[core:代码分析 VirtualCardService.java / VirtualCardQueryService.java；来源:研发文档 04-JSF接口能力.md]

##### 1. VirtualCardExportService（非混合结算，老版本，单一卡类型抵扣）

| 方法 | 用途 |
|------|------|
| getVirtualCardByKeys | 按卡号集合查询虚拟卡（下单场景）|
| getVirtualCardByKeysBeforeBind | 绑卡前按卡号查询（YHD有pin，其他渠道无pin）|
| getVirtualCardByPage | 分页查询虚拟卡（返回可用/不可用卡数、可用总金额）|
| bindVirtualCard | 绑定虚拟卡（卡号/卡密）|
| useVirtualCard | 使用虚拟卡（下单扣款）|
| rollBackVirtualCard | 回滚虚拟卡（含赠金回滚、红包回滚、月卡、即买即用充值）|
| checkVirtualCard | 下单前校验礼品卡有效性（可选校验金额）|

**rollBackVirtualCard 参数与路由（2026-12 变更）**：可执行校验只保留 param、pin 非空；`virtualCardAmount/originId/orgId/giftCardType` 的非空校验已移除，`giftCardType=null` 默认路由 giftCard。`RollBackVirtualCardParameter` 新增 `extMap` 并传入 `RollbackCardParam`。export 注释仍写 orgId 必填，与执行代码不一致，以可执行校验为准；缺失金额/来源/机构仍可能影响旧分支下游，不能解释为所有场景均可安全缺省。[core:代码分析 2026-12 RollbackCardServiceImpl.java:22-51、RollBackVirtualCardParameter.java:20-27,58-62,169-174、RollbackCardGCAServiceImpl.java:111-116，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

##### 2. VirtualCardService（混合结算，新版本，E卡+品牌卡+赠金+月卡混合）

| 方法 | 用途 |
|------|------|
| queryVirtualCard | 分页查询虚拟卡（混合结算）|
| selectVirtualCard | 选卡试算（含顺手充、即买即用、月卡代充、总折扣汇总）|
| useVirtualCard | 用卡扣款（含赠金总额、顺手充、即买即用、月卡）|
| batchUseVirtualCard | 批量用卡（多订单 OrderUseCardVO）|
| batchRollbackVirtualCard | 批量回滚（多订单，含预售定金）|

##### 3. VirtualCardQueryService（按SKU查询 + 充值推荐）

| 方法 | 用途 |
|------|------|
| queryAllVirtualCardsBySkus | 按SKU列表匹配查询虚拟卡 |
| recommendRechargeInfo | 推荐充值方案（mode=recommend推荐/submitCheck提单校验；返回档位列表、SKU可用卡、混合选卡试算、月卡推荐、实名认证结果）|
| recommendRechargeInfoForGroup | 群组推荐充值 |

##### 4. MyVirtualCardService（"我的京东"：汇总/列表/详情/充值/协议/转账）

| 方法 | 用途 |
|------|------|
| queryVirtualCardBaseInfo | 查询虚拟卡汇总（各类卡分组）|
| queryVirtualCardForPage | 分页查询虚拟卡列表 |
| queryVirtualCardRechargeInfo | 查询充值档位信息 |
| queryPropertyDetailById | 查询卡详情（余额/明细）|
| queryPropertyHistoryListForPage | 分页查询历史卡列表 |
| submitRecharge | 提交充值请求（含防重uuid、收礼用户、风控透传）|
| queryUserAgreement / signAgreement | 查询/签署用户协议 |
| applyTransferRecharge | 申请膨胀金转移充值 |
| queryRechargeOrder / queryRechargeOrderForType | 查询充值订单 / 按类型查询 |
| queryCardBalanceByVendor | 按商家 vendorId 批量+pin 查卡余额（适用店铺/直播间会员 tab），出参按 vendorId 聚合、子卡按 memberId [core:代码分析 MyVirtualCardService.java] |
| queryRechargeInfoByVendor | 按商家 vendorId 批量查充值活动+档位（extMap 支持 recommend/needRechargeUrl/channel）[core:代码分析 MyVirtualCardService.java] |

##### 5. ClaimFundService（跨境汇款自助认款）

| 方法 | 用途 |
|------|------|
| queryOrderClaimFund | 查询订单维度认领单 |
| queryClaimFundDetail | 查询认领单详情（金额/币种/状态/凭证/汇款公司）|
| createClaimFund | 创建认领单（含防重bizNo、备查ID、凭证截图、订单认款列表）|
| claimXbpCallback | XBP审批结果回调 |

##### 6. MyVirtualCardApiService（Color网关适配，入参统一 Map<String,Object>）

| 方法 | 用途 |
|------|------|
| queryVirtualCardBaseInfo | 查询虚拟卡汇总（Color）[core:代码分析 MyVirtualCardApiService.java] |
| queryPropertyDetailById | 查询卡详情（Color）|
| submitRechargeAPI | 提交充值（Color）|
| queryVirtualCardRechargeInfo | 查询充值档位（Color）|
| applyTransferRechargeAPI | 申请膨胀金转充值（Color）|
| queryRechargeOrderForTypeAPI | 按类型查充值订单（Color）|
| checkCustomerOrNotAPI | 检查是否为客户（查CRM）|
| quickOpenMemberCardAPI | 快速开通会员卡。2026-11 行为重构（对外契约 Result<Boolean> 与 Color 入参形态不变）：前置调用户服务查用户 flagInfo，失败/空标终止开卡返回 FAIL『查询用户信息失败』（防权益误发）→ 强制覆盖 collectRightFlag=true（即使上游已传）→ 改调 CRM 批量开卡 batchOpenMemberCard（旧为单卡 quickOpenMemberCard）→ 按 brandId 从 bindResultMap 拆明细映射结果：null/整体 failure→FAIL、明细缺失→FAIL『批量开卡结果明细缺失』、CrmResult.SUCCESS→SUCCESS、否则 FAIL 透传明细 msg。[core:代码分析 MyVirtualCardApiServiceImpl.java:258-326,416 2026-11] |
| queryCardBalanceByVendorAPI | 按商家批量查卡余额（Color）[core:代码分析 MyVirtualCardApiService.java] |
| queryRechargeInfoByVendorAPI | 按商家批量查充值活动+档位（Color）[core:代码分析 MyVirtualCardApiService.java] |

> 通用设计：所有 Impl 仅做参数转换+异常包装，逻辑委托内部 XxxService（2026-11 例外：MyVirtualCardApiServiceImpl 的 quickOpenMemberCardAPI 直接注入 RPC 调用，见该行注）；ClaimFund/MyVirtualCard 系列统一 try-catch 返回 SYSTEM_EXCEPTION，VirtualCardService/Export 系列异常由调用方处理；部分接口自动补充 SubAssetSystemParam（joneName/serverIp/platform=3/country=CN）；所有接口透传 uniformBizInfo（国际化语言）。[来源:研发文档 04-JSF接口能力.md]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#对外 JSF 接口总览` |
