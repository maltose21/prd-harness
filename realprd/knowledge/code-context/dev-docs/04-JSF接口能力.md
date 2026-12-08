# 卡中台 JSF 接口能力文档

## 概述

卡中台对外暴露 6 个 JSF 接口服务，覆盖虚拟卡查询/选卡/用卡/回滚、充值推荐、资金认领等核心能力。所有接口通过 hessian 序列化，支持主备机房自动切换。

---

## 一、VirtualCardExportService（非混合结算虚拟卡服务）

**接口**: `com.jd.trade.card.export.VirtualCardExportService`  
**实现**: `VirtualCardExportServiceImpl`  
**JSF别名**: `${cmp.jsf.card.alias}` / `${cmp.jsf.card.alias.write}`（读写分离）  
**场景**: 非混合结算场景的虚拟卡抵扣金额试算，适用于下单流程中的礼品卡操作

### 1.1 getVirtualCardByKeys — 按Key查询虚拟卡

| 项目 | 内容 |
|------|------|
| **入参** | `VirtualCardByKeysParameter` |
| **出参** | `VirtualCardKeysResult` |
| **核心入参字段** | pin(用户)、cardKeys(卡号集合)、productList(商品列表)、originId(渠道号)、buId(事业部)、supportCardBrandSet(卡品牌) |
| **核心出参字段** | finish(是否完成)、code(状态码)、msg(消息)、virtualCard(VirtualCardListVO卡列表) |

**处理流程**:
1. 设置 queryType = QUERY_BY_KEYS
2. 委托 `QueryCardByKeyServiceImpl.service()` 执行查询
3. 返回结果（含 uniformBizInfo 透传）

---

### 1.2 getVirtualCardByKeysBeforeBind — 绑卡前按Key查询

| 项目 | 内容 |
|------|------|
| **入参** | `VirtualCardByKeysParameter` |
| **出参** | `VirtualCardKeysResult` |
| **说明** | 与下单流程无关，YHD入参有pin，其他渠道无pin |

**处理流程**:
1. 设置 queryType = QUERY_BY_KEYS_BEFORE_BIND
2. 委托 `QueryCardByKeyServiceImpl.service()` 执行查询

---

### 1.3 getVirtualCardByPage — 分页查询虚拟卡

| 项目 | 内容 |
|------|------|
| **入参** | `VirtualCardByPageParameter` |
| **出参** | `VirtualCardListResult` |
| **核心入参字段** | pin、pageMap(分页信息)、productList(商品列表)、virCardAttr(扩展属性)、buId、supportCardBrandSet |
| **核心出参字段** | virtualCard(卡列表)、availableECardsTotal(可用卡数)、unAvailableECardsTotal(不可用卡数)、cardTypeSet(用户卡类型集合)、availableAmountTotal(可用总金额) |

**处理流程**:
1. 委托 `QueryCardByPageServiceImpl.service()` 执行分页查询
2. 返回结果（含可用/不可用卡数统计）

---

### 1.4 bindVirtualCard — 绑定虚拟卡

| 项目 | 内容 |
|------|------|
| **入参** | `BindVirtualCardParameter` |
| **出参** | `VirtualCardRequestResult` |
| **核心入参字段** | pin、bindCard(VirtualCardBindVO 卡号/卡密)、buId |

**处理流程**:
1. 委托 `BindCardServiceImpl.service()` 执行绑卡
2. 返回操作结果

---

### 1.5 useVirtualCard — 使用虚拟卡

| 项目 | 内容 |
|------|------|
| **入参** | `UseVirtualCardParameter` |
| **出参** | `VirtualCardRequestResult` |
| **核心入参字段** | pin、orderId(订单号)、useCard(VirtualCardUseVO 用卡详情)、productList(商品列表)、orgId(机构)、buId、supportCardBrandSet |

**处理流程**:
1. 委托 `UseCardServiceImpl.service()` 执行用卡扣款
2. 返回操作结果

---

### 1.6 rollBackVirtualCard — 回滚虚拟卡

| 项目 | 内容 |
|------|------|
| **入参** | `RollBackVirtualCardParameter` |
| **出参** | `VirtualCardRequestResult` |
| **核心入参字段** | pin、orderId(订单号)、virtualCardAmount(回滚金额)、orgId、giftCardType(卡类型)、buId、cardSubAssetInfoVoList(赠金回滚列表)、rollbackHongBaoSend(是否回滚红包)、monthlyCardUseVo(月卡信息)、rechargeStepInfoVos(即买即用充值信息) |

**处理流程**:
1. 构建 SubAssetSystemParam 补充系统参数（应用名、IP、平台码、国家码）
2. 委托 `RollbackCardServiceImpl.service()` 执行回滚
3. 返回操作结果

---

### 1.7 checkVirtualCard — 下单前校验礼品卡有效性

| 项目 | 内容 |
|------|------|
| **入参** | `CheckVirtualCardParameter` |
| **出参** | `VirtualCardRequestResult` |
| **核心入参字段** | pin、virtualCardList(卡列表)、productList(商品列表)、validateUsingAmount(是否校验金额)、orgId、walmartAvailable(沃尔玛标识)、buId、supportCardBrandSet |

**处理流程**:
1. 委托 `CheckCardServiceImpl.service()` 执行有效性校验
2. 返回校验结果

---

## 二、VirtualCardService（混合结算虚拟卡服务）

**接口**: `com.jd.trade.card.export.integrate.service.VirtualCardService`  
**实现**: `VirtualCardServiceImpl`  
**JSF别名**: `${cmp.jsf.card.alias}` / `${cmp.jsf.card.alias.write}`  
**场景**: 礼品卡混合结算场景（支持E卡+赠金+月卡等多种资产混合使用）

### 2.1 queryVirtualCard — 分页查询虚拟卡

| 项目 | 内容 |
|------|------|
| **入参** | `VirtualCardPageParam` |
| **出参** | `VirtualCardPageResult` |

**处理流程**:
1. 构建 SubAssetSystemParam 补充系统参数
2. 委托 `QueryVirtualCardService.execute()` 执行查询
3. 返回分页结果

---

### 2.2 selectVirtualCard — 选择虚拟卡（试算）

| 项目 | 内容 |
|------|------|
| **入参** | `VirtualCardSelectParam` |
| **出参** | `VirtualCardSelectResult` |
| **核心入参字段** | originId(渠道)、businessEnv(业务环境)、queryType(1普通/2绑卡前)、selectVirtualCards(选卡详情Set)、products(商品列表)、recharge(顺手充信息)、authAccountInfoVO(认证账户)、userInfoVO(用户信息)、subAssetSystemParam(赠金系统参数)、rechargeStepInfoVos(即买即用信息)、monthlyCardForCreditRechargeCardSelectInfos(月卡代充信息) |
| **核心出参字段** | virtualCardResultMap(各类型卡勾选详情Map)、rechargeResult(顺手充结果)、directRechargeResultVo(即买即用试算)、totalDiscountVo(总折扣汇总)、monthlyDirectRechargeResultList(月卡即买即用) |

**处理流程**:
1. 构建 SubAssetSystemParam 补充系统参数
2. 委托 `SelectVirtualCardService.execute()` 执行选卡试算
3. 返回选卡结果（含各类型卡抵扣明细和折扣信息）

---

### 2.3 useVirtualCard — 使用虚拟卡

| 项目 | 内容 |
|------|------|
| **入参** | `VirtualCardUseParam` |
| **出参** | `VirtualCardUseResult` |
| **核心入参字段** | orderId(订单号)、orgId(机构)、totalAmount(抵扣本金总金额)、useVirtualCards(用卡详情列表)、products(商品列表)、rechargeUse(顺手充使用信息)、authAccountInfoVO、userInfoVO、subAssetSystemParam、subAssetTotalAmountForOrder(赠金总额)、rechargeStepInfoVos(即买即用)、monthlyCardUseVo(月卡使用) |
| **核心出参字段** | result(使用结果)、orderExtMap(订单扩展信息)、cardSubAssetInfoVoList(子资产信息列表) |

**处理流程**:
1. 构建 SubAssetSystemParam 补充系统参数
2. 委托 `UseVirtualCardService.execute()` 执行用卡扣款
3. 返回用卡结果

---

### 2.4 batchUseVirtualCard — 批量使用虚拟卡

| 项目 | 内容 |
|------|------|
| **入参** | `VirtualCardBatchUseParam` |
| **出参** | `VirtualCardUseResult` |
| **核心入参字段** | originId(渠道)、businessEnv(业务环境)、orderUseCards(List<OrderUseCardVO> 多订单用卡信息) |

**处理流程**:
1. 委托 `BatchUseVirtualCardService.execute()` 批量执行
2. 返回用卡结果

---

### 2.5 batchRollbackVirtualCard — 批量回滚虚拟卡

| 项目 | 内容 |
|------|------|
| **入参** | `VirtualCardBatchRollbackParam` |
| **出参** | `VirtualCardRollbackResult` |
| **核心入参字段** | originId(渠道)、businessEnv(业务环境)、orders(List<OrderVO> 多订单信息) |

**处理流程**:
1. 委托 `BatchRollbackVirtualCardService.execute()` 批量回滚
2. 返回回滚结果

---

## 三、VirtualCardQueryService（虚拟卡查询服务）

**接口**: `com.jd.trade.card.export.integrate.service.VirtualCardQueryService`  
**实现**: `VirtualCardQueryServiceImpl`  
**JSF别名**: `${cmp.jsf.card.alias}`  
**场景**: 按SKU查询匹配虚拟卡、推荐充值方案

### 3.1 queryAllVirtualCardsBySkus — 按SKU列表查询虚拟卡

| 项目 | 内容 |
|------|------|
| **入参** | `QuerySkuVirtualCardParam` |
| **出参** | `Result<CardQueryResultVo>` |

**处理流程**:
1. 委托 `QueryAllVirtualCardsBySkusService.execute()` 按SKU匹配查询
2. 返回卡查询结果

---

### 3.2 recommendRechargeInfo — 推荐充值方案

| 项目 | 内容 |
|------|------|
| **入参** | `RecommendRechargeInfoParam` |
| **出参** | `Result<RecommendRechargeInfoResult>` |
| **核心入参字段** | pin(用户)、bizSceneCode(业务场景)、businessEnvVO(业务环境)、riskInfoVo(风控参数)、selectVirtualCards(选卡详情)、products(商品列表)、orderExtVo(订单扩展)、rechargeStepInfoVos(即买即用)、targetCardInfoVos(目标卡信息)、authAccountInfoVO(认证)、userInfoVO(用户)、mode(recommend推荐/submitCheck提单校验) |
| **核心出参字段** | rechargeInfoList(推荐充值档位列表)、skuSuitCardResultVo(SKU可用卡结果)、mixModeSelectResult(混合结算选卡试算)、monthlyCardRecommendVo(月卡推荐)、realNameVerifyResultVo(实名认证结果)、bizSceneCode(业务场景) |

**处理流程**:
1. 构建 SubAssetSystemParam（joneName=virtual-card-sdk, serverIp, platform=3, country=CN）
2. 委托 `RecommendRechargeInfoService.execute()` 查询推荐充值信息
3. 返回推荐结果（含档位列表、可用卡信息、月卡推荐等）

---

### 3.3 recommendRechargeInfoForGroup — 群组推荐充值

| 项目 | 内容 |
|------|------|
| **入参** | `GroupRecommendRechargeInfoParam` |
| **出参** | `Result<GroupRecommendRechargeInfoResult>` |

**处理流程**:
1. 委托 `GroupRecommendRechargeInfoService.execute()` 查询群组推荐
2. 返回群组推荐充值结果

---

## 四、MyVirtualCardService（我的虚拟卡服务）

**接口**: `com.jd.trade.card.export.integrate.service.MyVirtualCardService`  
**实现**: `MyVirtualCardServiceImpl`  
**JSF别名**: `${cmp.jsf.card.alias}`  
**场景**: "我的京东"场景，卡汇总/列表/详情/充值/协议/转账

### 4.1 queryVirtualCardBaseInfo — 查询虚拟卡汇总

| 项目 | 内容 |
|------|------|
| **入参** | `PropertyQueryGroupParam` |
| **出参** | `Result<List<PropertyGroupVO>>` |

**处理流程**: 委托 `QueryVirtualCardBaseInfoService.execute()` 查询各类卡汇总信息

---

### 4.2 queryVirtualCardForPage — 分页查询虚拟卡列表

| 项目 | 内容 |
|------|------|
| **入参** | `PropertyQueryListParam` |
| **出参** | `PageResult<PropertyVO>` |

**处理流程**: 委托 `QueryVirtualCardForPageService.execute()` 分页查询

---

### 4.3 queryVirtualCardRechargeInfo — 查询充值档位信息

| 项目 | 内容 |
|------|------|
| **入参** | `RechargeInfoGroupQueryParam` |
| **出参** | `Result<List<RechargeInfoVo>>` |
| **核心入参字段** | 内含 `RechargeInfoQueryParam` 列表，每个包含：type(资产类型)、subType(子类型编码)、eid(实体ID)、activityId(活动ID)、activityType(活动类型)、memberId(品牌ID)、vendorId(商家ID)、extMap(扩展) |

**处理流程**: 委托 `QueryVirtualCardRechargeInfoService.execute()` 查询充值档位

---

### 4.4 queryPropertyDetailById — 查询卡详情

| 项目 | 内容 |
|------|------|
| **入参** | `PropertyDetailQueryParam` |
| **出参** | `Result<PropertyDetailResultVO>` |

**处理流程**: 委托 `QueryVirtualCardDetailByIdService.execute()` 查询指定卡的余额和明细

---

### 4.5 queryPropertyHistoryListForPage — 分页查询历史卡列表

| 项目 | 内容 |
|------|------|
| **入参** | `PropertyQueryListParam` |
| **出参** | `PageResult<PropertyVO>` |

**处理流程**: 委托 `QueryPropertyHistoryForPageService.execute()` 查询历史列表

---

### 4.6 submitRecharge — 提交充值请求

| 项目 | 内容 |
|------|------|
| **入参** | `SubmitRechargeParam` |
| **出参** | `Result<SubmitRechargeResultVo>` |
| **核心入参字段** | pin(用户)、uuid(防重标识)、eid(设备ID)、memberId(品牌ID)、activityId(活动ID)、activityType(活动类型)、businessEnvVO(业务环境)、rechargePriceInfoParam(充值项目信息)、rechargeSourceVo(充值来源)、autoRechargeInfoVo(自动充值)、acceptUserInfoVo(收礼用户)、activityName、rechargeBizScene(业务场景)、userRightsInfo(用户权益)、riskExtendMap(风控透传) |

**处理流程**: 委托 `SubmitVirtualCardRechargeService.execute()` 提交充值

---

### 4.7 queryUserAgreement — 查询用户协议

| 项目 | 内容 |
|------|------|
| **入参** | `UserAgreementParam` |
| **出参** | `Result<UserAgreementResult>` |
| **核心入参字段** | pin(用户PIN)、agreementType(协议类型) |
| **核心出参字段** | pin、agreementType、agreementContent(内容)、agreementSource(来源)、agreementStatus(状态)、agreementTime(时间) |

**处理流程**: 委托 `QueryUserAgreementService.execute()` 查询

---

### 4.8 signAgreement — 签署用户协议

| 项目 | 内容 |
|------|------|
| **入参** | `UserAgreementParam` |
| **出参** | `Result<UserAgreementResult>` |
| **核心入参字段** | pin、agreementType、agreementContent(协议内容,必传)、agreementSource(来源,必传) |

**处理流程**: 委托 `SignUserAgreementService.execute()` 签署

---

### 4.9 applyTransferRecharge — 申请膨胀金转移充值

| 项目 | 内容 |
|------|------|
| **入参** | `ApplyTransferRechargeParam` |
| **出参** | `Result<ApplyTransferRechargeResult>` |

**处理流程**: 委托 `ApplyTransferRechargeService.execute()` 执行转充值申请

---

### 4.10 queryRechargeOrder — 查询充值订单

| 项目 | 内容 |
|------|------|
| **入参** | `QueryRechargeOrderParam` |
| **出参** | `Result<RechargeOrderInfo>` |

**处理流程**: 委托 `QueryRechargeOrderService.execute()` 查询

---

### 4.11 queryRechargeOrderForType — 按类型查询充值订单

| 项目 | 内容 |
|------|------|
| **入参** | `QueryRechargeOrderForTypeParam` |
| **出参** | `Result<RechargeOrderForTypeResult>` |

**处理流程**: 委托 `QueryRechargeOrderForTypeService.execute()` 查询

---

## 五、ClaimFundService（资金认领服务）

**接口**: `com.jd.trade.card.export.integrate.service.ClaimFundService`  
**实现**: `ClaimFundServiceImpl`  
**JSF别名**: `${cmp.jsf.card.alias}` / `${cmp.jsf.card.alias.write}`  
**场景**: 跨境汇款自助认领资金

### 5.1 queryOrderClaimFund — 查询订单维度认领单

| 项目 | 内容 |
|------|------|
| **入参** | `OrderClaimFundQueryParam` |
| **出参** | `Result<OrderClaimFundQueryResult>` |

**处理流程**: 委托 `QueryOrderClaimFundService.execute()` 查询

---

### 5.2 queryClaimFundDetail — 查询认领单详情

| 项目 | 内容 |
|------|------|
| **入参** | `ClaimFundQueryParam` |
| **出参** | `Result<ClaimFundQueryResult>` |
| **核心入参字段** | pin(用户)、claimFundId(认领单ID)、orderId(订单ID) |
| **核心出参字段** | claimFundId(认领单号)、bizNo(业务单号)、pin、totalAmount(总金额)、currency(币种)、status(状态)、transferAccount(转账账户)、voucherImgList(凭证截图)、orderIdList(订单列表)、remittanceCompany(汇款公司)、remittanceTime(汇款时间) |

**处理流程**: 委托 `QueryClaimFundDetailService.execute()` 查询详情

---

### 5.3 createClaimFund — 创建认领单

| 项目 | 内容 |
|------|------|
| **入参** | `ClaimFundParam` |
| **出参** | `Result<ClaimFundResult>` |
| **核心入参字段** | bizNo(业务单号,防重)、pin(用户)、totalAmount(总金额)、currency(币种)、transferAccount(转账账户)、collectId(备查ID)、remittanceCompany(汇款公司)、remittanceTime(汇款时间)、voucherImgList(凭证截图)、orderIdList(订单认款信息列表)、appName(调用方) |
| **核心出参字段** | claimFundId(认领单ID) |

**处理流程**: 委托 `CreateClaimFundService.execute()` 创建认领单

---

### 5.4 claimXbpCallback — XBP审批结果回调

| 项目 | 内容 |
|------|------|
| **入参** | `XbpApiCallbackParam` |
| **出参** | `Result<XbpApiCallbackResult>` |

**处理流程**: 委托 `ClaimXbpApiCallBackService.execute()` 处理XBP审核回调

---

## 六、MyVirtualCardApiService（Color网关适配服务）

**接口**: `com.jd.trade.card.export.integrate.color.MyVirtualCardApiService`  
**实现**: `MyVirtualCardApiServiceImpl`  
**JSF别名**: `${cmp.jsf.card.alias}`  
**场景**: Color网关对外暴露的API适配层，入参统一为 `Map<String, Object>`

### 6.1 queryPropertyDetailById — 查询卡详情（Color）

| 项目 | 内容 |
|------|------|
| **入参** | `Map<String, Object> params` |
| **出参** | `Result<PropertyDetailResultVO>` |

**处理流程**:
1. 从 Map 中提取 body/pin，校验非空
2. 反序列化为 `PropertyDetailQueryParam`
3. 委托 `MyVirtualCardServiceImpl.queryPropertyDetailById()` 执行

---

### 6.2 submitRechargeAPI — 提交充值（Color）

| 项目 | 内容 |
|------|------|
| **入参** | `Map<String, Object> params` |
| **出参** | `Result<SubmitRechargeResultVo>` |

**处理流程**:
1. 从 Map 中解析构建 `SubmitRechargeParam`（提取body/pin/ip/eid）
2. 委托 `SubmitVirtualCardRechargeService.execute()` 执行充值

---

### 6.3 queryVirtualCardRechargeInfo — 查询充值档位（Color）

| 项目 | 内容 |
|------|------|
| **入参** | `Map<String, Object> params` |
| **出参** | `Result<List<RechargeInfoVo>>` |

**处理流程**:
1. 从 Map 中解析构建 `RechargeInfoGroupQueryParam`
2. 委托 `QueryVirtualCardRechargeInfoService.execute()` 查询

---

### 6.4 applyTransferRechargeAPI — 申请膨胀金转充值（Color）

| 项目 | 内容 |
|------|------|
| **入参** | `Map<String, Object> params` |
| **出参** | `Result<ApplyTransferRechargeResult>` |

**处理流程**:
1. 从 Map 中解析构建 `ApplyTransferRechargeParam`
2. 委托 `ApplyTransferRechargeService.execute()` 执行

---

### 6.5 queryRechargeOrderForTypeAPI — 按类型查充值订单（Color）

| 项目 | 内容 |
|------|------|
| **入参** | `Map<String, Object> params` |
| **出参** | `Result<RechargeOrderForTypeResult>` |

**处理流程**:
1. 从 Map 中解析构建 `QueryRechargeOrderForTypeParam`
2. 委托 `QueryRechargeOrderForTypeService.execute()` 查询

---

### 6.6 checkCustomerOrNotAPI — 检查是否为客户（Color）

| 项目 | 内容 |
|------|------|
| **入参** | `Map<String, Object> params` |
| **出参** | `Result<Boolean>` |

**处理流程**:
1. 从 Map 中解析 CrmBaseParam 和 CustomerParam
2. 注入 eid/ip/pin
3. 调用 `CustomerReadService.checkCustomerOrNot()` 查询CRM

---

### 6.7 quickOpenMemberCardAPI — 快速开通会员卡（Color）

| 项目 | 内容 |
|------|------|
| **入参** | `Map<String, Object> params` |
| **出参** | `Result<Boolean>` |

**处理流程**:
1. 从 Map 中解析 CrmBaseParam 和 MemberCardDTO
2. 注入 eid/ip/pin
3. 调用 `MemberOpenCardService.quickOpenMemberCard()` 开通会员卡

---

## 附录：通用设计模式

| 模式 | 说明 |
|------|------|
| **门面委托** | 所有 Impl 类仅做参数转换和异常包装，实际逻辑委托给内部 XxxService |
| **异常处理** | ClaimFund/MyVirtualCard 系列统一 try-catch 返回 SYSTEM_EXCEPTION；VirtualCardService/Export 系列无 try-catch，异常由调用方处理 |
| **uniformBizInfo** | 所有接口透传国际化语言信息 |
| **SubAssetSystemParam** | 部分接口自动补充系统参数（joneName、serverIp、platform、country） |
| **读写分离** | VirtualCardExportService/VirtualCardService/ClaimFundService 提供读写两组 JSF alias |
