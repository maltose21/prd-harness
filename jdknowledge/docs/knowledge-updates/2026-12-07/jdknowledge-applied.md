# jdknowledge 代码知识写入对账（2026-12-08）

> 用户已明确选择“按报告写入”。本文件记录实际回写结果；候选包仍保持只读，不改写其建议日期或候选状态。

## 结论

- System facts：48 条新增、7 条更新均已写入正文并同步 README；2 条 duplicate 未修改。所有新增/更新卡的实际 `last_verified` 均为 `2026-12-08`。
- 证据：55 张新增/更新卡逐条保留 `source_type=code_verified`、target commit、源码文件、行号与锚点；程序对账无缺失。
- 能力地图：P2 inbox 新增 7 条、更新 1 条；capability-index 仅登记 8 条 `pending_review` 建议，未把新候选加入 ready 能力、域路由、matched capabilities 或调用边。
- 冲突：C-001~C-010 已按报告登记到 `product-prd-framework/_meta/conflicts.md`，只记录代码现状和待核，不统一跨仓资金 SN、调度或审批口径。
- 边界：`asset`、`asset-shop` 继续 `BLOCKED_source_missing`；未提交、未 pull/checkout、未修改 v2 cards，未改候选包或无关用户文件。

## 数量对账

| 仓库 | 新增 | 更新 | duplicate 不改 | target commit |
|---|---:|---:|---:|---|
| fin-point-mall | 8 | 2 | 1 | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` |
| jd-sep | 6 | 2 | 0 | `0fc07665df029cd8dbaffa8e94ed09423e79f54d` |
| jifen-soa | 5 | 0 | 0 | `3d7f56006d3974bc1fcf726529f342aecba02ae1` |
| jingbean_erp | 1 | 0 | 0 | `518a08920beffbbaa99c23bc6e8f518d92e22084` |
| marketingbeans | 1 | 0 | 0 | `10fea262e5793ade09c6af769cc4635abf0c7273` |
| newadmin.jpos | 17 | 1 | 0 | `6296ee46f2e0a103f7752a3289610d7fed5902e6` |
| newsoa.jpos | 10 | 2 | 1 | `03e8fcc332520563f7e4870f94e44233c4c57c82` |
| **合计** | **48** | **7** | **2** | 7 仓 |

## System facts 逐条对账（57 条）

结果列中的“正文+README”均已实际检查；duplicate 行在写入前后保持逐字一致。

| 候选 | 稳定 ID | 结果 | 实际目标文件 | target commit | 代码证据 |
|---|---|---|---|---|---|
| F-001 | `fin-point-mall-R033` | 已新增：正文 1 条 + README 1 行 | `applications/fin-point-mall/system_facts/capabilities.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/api/impl/ExchangeOrderRecoveryApiImpl.java:47#ExchangeOrderRecoveryApiImpl.findStuckSagaTransactions` |
| F-002 | `fin-point-mall-R034` | 已新增：正文 1 条 + README 1 行 | `applications/fin-point-mall/system_facts/business-rules.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/waretype/JdPayCouponWareTypeRecoveryStrategy.java:51#JdPayCouponWareTypeRecoveryStrategy.supports`<br>`fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/handler/CancelExchangeSagaExceptionHandler.java:90#CancelExchangeSagaExceptionHandler.validate` |
| F-003 | `fin-point-mall-R035` | 已新增：正文 1 条 + README 1 行 | `applications/fin-point-mall/system_facts/events.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/job/ExceptionExchangeOrderSagaAutoRecoveryJob.java:33#ExceptionExchangeOrderSagaAutoRecoveryJob.execute`<br>`fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:193#ExchangeOrderRecoveryDomainService.handleDbGroups`<br>`fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/ducc/gateway/impl/DuccGatewayImpl.java:694#DuccGatewayImpl.isRetryCountOver/getStuckDuration` |
| F-004 | `fin-point-mall-R036` | 已新增：正文 1 条 + README 1 行 | `applications/fin-point-mall/system_facts/business-rules.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/exchange/repository/converter/QueryBuilderConverter.java:84#QueryBuilderConverter 时间窗口补齐` |
| F-005 | `fin-point-mall-R037` | 已新增：正文 1 条 + README 1 行 | `applications/fin-point-mall/system_facts/business-rules.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java:492#JdPassSubmitOrderGatewayImpl.addStockParam` |
| F-006 | `fin-point-mall-R038` | 已新增：正文 1 条 + README 1 行 | `applications/fin-point-mall/system_facts/business-rules.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/mq/impl/OrderRightExpireGatewayImpl.java:58#OrderRightExpireGatewayImpl 权益过期终态校验` |
| F-007 | `fin-point-mall-R039` | 已新增：正文 1 条 + README 1 行 | `applications/fin-point-mall/system_facts/common-risks.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/transaction/service/impl/TransactionOrderServiceImpl.java:83#TransactionOrderServiceImpl.updateOrderStatus` |
| F-008 | `fin-point-mall-R040` | 已新增：正文 1 条 + README 1 行 | `applications/fin-point-mall/system_facts/events.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/transaction/repository/impl/TransactionRepositoryImpl.java:109#TransactionRepositoryImpl.findRetryNodeByTxId` |
| F-009 | `fin-point-mall-R017` | 已更新：正文 1 条 + README 1 行 | `applications/fin-point-mall/system_facts/business-rules.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/score/converter/ScoreParamConverter.java:78#ScoreParamConverter 回滚参数转换` |
| F-010 | `fin-point-mall-R019` | 已更新：正文 1 条 + README 1 行 | `applications/fin-point-mall/system_facts/business-rules.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/rights/service/impl/RiskControlService.java:113#RiskControlService.checkRiskForSubmitExchange/checkRcsRisk` |
| F-011 | `fin-point-mall-R025` | duplicate：未修改正文或 README | `applications/fin-point-mall/system_facts/business-rules.md` | `7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e` | `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/point/service/impl/PointServiceImpl.java:76#PointServiceImpl.rollbackDeductPointFromCancel` |
| F-012 | `jd-sep-R040` | 已新增：正文 1 条 + README 1 行 | `applications/jd-sep/system_facts/business-rules.md` | `0fc07665df029cd8dbaffa8e94ed09423e79f54d` | `jd-sep:jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareInventoryServiceImpl.java:114#ActivityWareInventoryServiceImpl.retryStockJob`<br>`jd-sep:jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:238#ActivitySupplementRecordMapper.claimForRetry` |
| F-013 | `jd-sep-R041` | 已新增：正文 1 条 + README 1 行 | `applications/jd-sep/system_facts/events.md` | `0fc07665df029cd8dbaffa8e94ed09423e79f54d` | `jd-sep:jd-sep-web-mq/src/main/java/com/jd/sep/mq/handler/ActivityWareEsSyncHandler.java:48#ActivityWareEsSyncHandler.onMessage`<br>`jd-sep:jd-sep-es/src/main/java/com/jd/sep/es/service/impl/ActivityWareEsServiceImpl.java:396#ActivityWareEsServiceImpl.saveOrUpdate` |
| F-014 | `jd-sep-R042` | 已新增：正文 1 条 + README 1 行 | `applications/jd-sep/system_facts/capabilities.md` | `0fc07665df029cd8dbaffa8e94ed09423e79f54d` | `jd-sep:jd-sep-web-man/src/main/java/com/jd/sep/man/api/controller/pointmall/ExchangeOrderRecoveryController.java:61#ExchangeOrderRecoveryController` |
| F-015 | `jd-sep-R043` | 已新增：正文 1 条 + README 1 行 | `applications/jd-sep/system_facts/business-rules.md` | `0fc07665df029cd8dbaffa8e94ed09423e79f54d` | `jd-sep:jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java:338#JdPaasSubmitOrderServiceImpl.addStockParam` |
| F-016 | `jd-sep-R044` | 已新增：正文 1 条 + README 1 行 | `applications/jd-sep/system_facts/business-rules.md` | `0fc07665df029cd8dbaffa8e94ed09423e79f54d` | `jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/utilService/ShopHandlerUtilService.java:530#ShopHandlerUtilService.cleanExtInfoOnRestrictionOff`<br>`jd-sep:jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java:330#ActivityWare.extInfo` |
| F-017 | `jd-sep-R045` | 已新增：正文 1 条 + README 1 行 | `applications/jd-sep/system_facts/business-rules.md` | `0fc07665df029cd8dbaffa8e94ed09423e79f54d` | `jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/WareCommonQueryListHandler.java:71#WareCommonQueryListHandler.checkParam/doProcess` |
| F-018 | `jd-sep-R027` | 已更新：正文 1 条 + README 1 行 | `applications/jd-sep/system_facts/business-rules.md` | `0fc07665df029cd8dbaffa8e94ed09423e79f54d` | `jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobBatchAddHandler.java:87#ActivityWareInventoryJobBatchAddHandler.doProcess` |
| F-019 | `jd-sep-R029` | 已更新：正文 1 条 + README 1 行 | `applications/jd-sep/system_facts/business-rules.md` | `0fc07665df029cd8dbaffa8e94ed09423e79f54d` | `jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobResultPageHandler.java:99#ActivityWareInventoryJobResultPageHandler.checkStatus`<br>`jd-sep:jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:323#ActivitySupplementRecordMapper.resultPage` |
| F-020 | `jifen-soa-R020` | 已新增：正文 1 条 + README 1 行 | `applications/jifen-soa/system_facts/data-model.md` | `3d7f56006d3974bc1fcf726529f342aecba02ae1` | `jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/EJoyskyPermissionType.java:5#EJoyskyPermissionType`<br>`jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/UserStatusEnums.java:13#UserStatusEnums`<br>`jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/ProcessTypeEnum.java:10#ProcessTypeEnum` |
| F-021 | `jifen-soa-R021` | 已新增：正文 1 条 + README 1 行 | `applications/jifen-soa/system_facts/data-model.md` | `3d7f56006d3974bc1fcf726529f342aecba02ae1` | `jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ActivityRule.java:259#ActivityRule 延期字段`<br>`jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/LogOperateType.java:56#LogOperateType.POOL_EXTENSION` |
| F-022 | `jifen-soa-R022` | 已新增：正文 1 条 + README 1 行 | `applications/jifen-soa/system_facts/data-model.md` | `3d7f56006d3974bc1fcf726529f342aecba02ae1` | `jifen-soa:jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ShieldApprovalLog.java:40#ShieldApprovalLog` |
| F-023 | `jifen-soa-R023` | 已新增：正文 1 条 + README 1 行 | `applications/jifen-soa/system_facts/business-rules.md` | `3d7f56006d3974bc1fcf726529f342aecba02ae1` | `jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/common/jingbean/jsf/impl/JingBeanPoolJsfRPCImpl.java:236#JingBeanPoolJsfRPCImpl.buildErpDept`<br>`jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/common/erp/impl/ErpServiceImpl.java:83#ErpServiceImpl.getUserDepartmentByErp` |
| F-024 | `jifen-soa-R024` | 已新增：正文 1 条 + README 1 行 | `applications/jifen-soa/system_facts/business-rules.md` | `3d7f56006d3974bc1fcf726529f342aecba02ae1` | `jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/copywriter/impl/ExpireUserAttributeServiceImpl.java:51#ExpireUserAttributeServiceImpl 空规则处理` |
| F-025 | `jingbean_erp-R012` | 已新增：正文 1 条 + README 1 行 | `applications/jingbean_erp/system_facts/data-model.md` | `518a08920beffbbaa99c23bc6e8f518d92e22084` | `jingbean_erp:jingbeanErp-export/src/main/java/com/jd/jingbeanErp/export/vo/ModifyBusinessAccountsReq.java:67#ModifyBusinessAccountsReq.erpDept`<br>`jingbean_erp:jingBeanErp-service/src/main/java/com/jd/jingBeanErp/service/impl/JingbeanManagerServiceImpl.java:438#JingbeanManagerServiceImpl 修改业务账户`<br>`jingbean_erp:jingBeanErp-dao/src/main/resources/sqlmap/mysql/BusinessAccount.xml:174#BusinessAccount.xml` |
| F-026 | `marketingbeans-R035` | 已新增：正文 1 条 + README 1 行 | `applications/marketingbeans/system_facts/business-rules.md` | `10fea262e5793ade09c6af769cc4635abf0c7273` | `marketingbeans:marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/Constants.java:76#Constants.TRANSACTION_CODE_LENGTH_MAX`<br>`marketingbeans:marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:637#IncomeServiceImpl.isIllegalParameters` |
| F-027 | `newadmin.jpos-R023` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:381#ActivityRiskApplicantServiceImpl.submitActivityApplicant`<br>`newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:387#ActivityRiskApprovalServiceImpl.submitActivityRiskApprover` |
| F-028 | `newadmin.jpos-R024` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:427#ActivityRiskApplicantServiceImpl.revokeActivityApplicantCancel`<br>`newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:438#ActivityRiskApprovalServiceImpl.revokeActivityRiskApprover` |
| F-029 | `newadmin.jpos-R025` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:213#ActivityRiskApprovalServiceImpl.insertRiskApproval/updateRiskApproval` |
| F-030 | `newadmin.jpos-R026` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/risk/impl/RiskServiceImpl.java:58#RiskServiceImpl.batchImportRiskApproval` |
| F-031 | `newadmin.jpos-R027` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/InterfaceActivityActionApi.java:700#InterfaceActivityActionApi.delayActivityParamVerification`<br>`newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:2499#ActivityServiceImpl.delayActivity` |
| F-032 | `newadmin.jpos-R028` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/common/activity/ActivityHelper.java:100#ActivityHelper.checkTargetIssueApplyCapability/resolveTargetIssueDisableReason`<br>`newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityActionApi.java:437#ActivityActionApi.appendBean` |
| F-033 | `newadmin.jpos-R029` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:123#TargetIssueApplyServiceImpl.submitApply` |
| F-034 | `newadmin.jpos-R030` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/common-risks.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueSubmitTokenHelper.java:55#TargetIssueSubmitTokenHelper.tryAcquire`<br>`newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueApplyNoGenerator.java:45#TargetIssueApplyNoGenerator.generate`<br>`newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueActivityLockHelper.java:52#TargetIssueActivityLockHelper.tryLock/unlock` |
| F-035 | `newadmin.jpos-R031` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/data-model.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueApplyStatus.java:27#ETargetIssueApplyStatus`<br>`newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueDetailStatus.java:17#ETargetIssueDetailStatus` |
| F-036 | `newadmin.jpos-R032` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/events.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:317#TargetIssueApplyServiceImpl 落库与补偿`<br>`newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/common/joysky/impl/TargetIssueJoySkySubmitServiceImpl.java:470#TargetIssueJoySkySubmitServiceImpl.saveProcessInstanceId2Db` |
| F-037 | `newadmin.jpos-R033` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueDetailQueryServiceImpl.java:60#TargetIssueDetailQueryServiceImpl` |
| F-038 | `newadmin.jpos-R034` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueStatServiceImpl.java:41#TargetIssueStatServiceImpl.stat` |
| F-039 | `newadmin.jpos-R035` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/util/ExcelPOIEventModel.java:294#ExcelPOIEventModel.SheetHandler` |
| F-040 | `newadmin.jpos-R036` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityFileActionApi.java:299#ActivityFileActionApi.validationPinListEnhance`<br>`newadmin.jpos:jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:20#TransactionCodeValidLengthUtil.invalidLength` |
| F-041 | `newadmin.jpos-R037` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:166#ShieldActionApi.shieldBeanUseApplyParamVerification`<br>`newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/shield/impl/ShieldApprovalLogServiceImpl.java:57#ShieldApprovalLogServiceImpl.shieldBeanUseApply` |
| F-042 | `newadmin.jpos-R038` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:327#ShieldActionApi.shieldBeanReturnApplyParamVerification`<br>`newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/shield/impl/ShieldApprovalLogServiceImpl.java:94#ShieldApprovalLogServiceImpl.shieldBeanReturnApply` |
| F-043 | `newadmin.jpos-R039` | 已新增：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-web/src/main/java/com/jd/jpos/action/api/business/BusinessInfoRecordActionApi.java:140#BusinessInfoRecordActionApi 保存校验` |
| F-044 | `newadmin.jpos-R001` | 已更新：正文 1 条 + README 1 行 | `applications/newadmin.jpos/system_facts/business-rules.md` | `6296ee46f2e0a103f7752a3289610d7fed5902e6` | `newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:907#ActivityServiceImpl.updateActivityApplicantAsync` |
| F-045 | `newsoa.jpos-R017` | 已新增：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/events.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityApplicantAuditStatusUpdateImpl.java:166#ActivityApplicantAuditStatusUpdateImpl.getActivityApplicantManage`<br>`newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityRiskApprovalAuditStatusUpdateImpl.java:190#ActivityRiskApprovalAuditStatusUpdateImpl.getActivityRiskApprovalManage` |
| F-046 | `newsoa.jpos-R018` | 已新增：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/events.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/PermissionCancelApprovalInstanceUpdateImpl.java:134#PermissionCancelApprovalInstanceUpdateImpl.updateApprovalInstanceStatus` |
| F-047 | `newsoa.jpos-R019` | 已新增：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/events.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/convert/UserStatusConverter.java:26#UserStatusConverter.fromErpStatus`<br>`newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/impl/UserStatusTaskServiceImpl.java:22#UserStatusTaskServiceImpl.syncUserStatus`<br>`newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:97#调度清单` |
| F-048 | `newsoa.jpos-R020` | 已新增：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/events.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/DouPoolExtensionApprovalInstanceUpdateImpl.java:119#DouPoolExtensionApprovalInstanceUpdateImpl.updateApprovalInstanceStatus`<br>`newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/exchange/ActivityMapper.xml:796#ActivityMapper.updateActivityTime` |
| F-049 | `newsoa.jpos-R021` | 已新增：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/events.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:56#TargetIssueAuditCallbackServiceImpl.handleAuditCallback`<br>`newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/targetissue/TargetIssueApplyMapper.xml:76#TargetIssueApply.updateAuditResult` |
| F-050 | `newsoa.jpos-R022` | 已新增：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/events.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:62#TargetIssueTaskGenerateServiceImpl.generateIssueTask/processOneBatch`<br>`newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:32#调度清单` |
| F-051 | `newsoa.jpos-R023` | 已新增：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/business-rules.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:212#JpeasTartgetAccountTaskService.awardJpeas` |
| F-052 | `newsoa.jpos-R024` | 已新增：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/events.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:342#JpeasTartgetAccountTaskService.writeBackIssueSuccess`<br>`newsoa.jpos:jpos-soa-dao/src/main/resources/sqlmap/targetissue/TargetIssueApplyDetailMapper.xml:90#TargetIssueApplyDetail.markRetrySuccess` |
| F-053 | `newsoa.jpos-R025` | 已新增：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/events.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueReconcileServiceImpl.java:83#TargetIssueReconcileServiceImpl.reconcileOneBatch`<br>`newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:33#调度清单` |
| F-054 | `newsoa.jpos-R027` | 已新增：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/events.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ShieldApprovalAuditStatusUpdateImpl.java:50#ShieldApprovalAuditStatusUpdateImpl.updateApprovalInstanceStatus`<br>`newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/trace/impl/ShieldApprovalLogTraceImpl.java:54#ShieldApprovalLogTraceImpl.updateApprovalInstanceStatus` |
| F-055 | `newsoa.jpos-R014` | 已更新：正文 1 条 + README 1 行 | `applications/newsoa.jpos/system_facts/business-rules.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:309#JpeasTartgetAccountTaskService.buildTargetAwardSn` |
| F-056 | `newsoa.jpos-R016` | 已更新：正文 1 条 + README 1 行；按 JSON 从 business-rules.md 迁至 events.md | `applications/newsoa.jpos/system_facts/events.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/JoySkyApprovalProcessListener.java:60#JoySkyApprovalProcessListener.handleMsg`<br>`newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/utils/JoySkyUtil.java:53#JoySkyUtil.convertToActivityAuditStatus` |
| F-057 | `newsoa.jpos-R015` | duplicate：未修改正文或 README | `applications/newsoa.jpos/system_facts/business-rules.md` | `03e8fcc332520563f7e4870f94e44233c4c57c82` | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:227#JpeasTartgetAccountTaskService.awardJpeas` |

## 能力候选逐条对账（8 条）

所有 `source_backed` 项均沿用报告中具有直接代码证据的方向；未把推断边写成源码已证边。P2 更新项 `p2-jd-sep-001` 合并既有职责与本次 Saga 代理增量，没有用增量描述覆盖原有能力。

| capability_id | 操作 | P2 inbox 实际结果 | capability-index 实际结果 | confidence | 证据锚点 |
|---|---|---|---|---|---|
| `p2-fin-point-mall-002` | add | 已新增 1 条 | 仅 1 条 pending_review 建议；未激活路由/能力/调用边 | source_backed | `fin-point-mall:fin-pointmall-app/.../ExchangeOrderRecoveryApiImpl.java:47`<br>`fin-point-mall:fin-pointmall-domain/.../JdPayCouponWareTypeRecoveryStrategy.java:51`<br>`jd-sep:jd-sep-web-man/.../ExchangeOrderRecoveryController.java:61` |
| `p2-jd-sep-001` | update | 已合并更新既有 1 条，并保留原有 source_facts/上下游 | 仅记录 edge-019 补充证据建议；既有边未改 | source_backed | `jd-sep:jd-sep-web-man/.../ExchangeOrderRecoveryController.java:61`<br>`jd-sep:jd-sep-web-man/src/main/resources/spring-config-jsf.xml:748` |
| `p2-newadmin-jpos-002` | add | 已新增 1 条 | 仅 1 条 pending_review 建议；未激活路由/能力/调用边 | source_backed | `newadmin.jpos:jpos-admin-service/.../ActivityRiskApplicantServiceImpl.java:381`<br>`newadmin.jpos:jpos-admin-service/.../ActivityRiskApprovalServiceImpl.java:387`<br>`jifen-soa:jifen-soa-rpc/.../EJoyskyPermissionType.java:5` |
| `p2-newsoa-jpos-002` | add | 已新增 1 条 | 仅 1 条 pending_review 建议；未激活路由/能力/调用边 | source_backed | `newsoa.jpos:jpos-soa-service/.../ActivityApplicantAuditStatusUpdateImpl.java:166`<br>`newsoa.jpos:jpos-soa-service/.../PermissionCancelApprovalInstanceUpdateImpl.java:134`<br>`newsoa.jpos:jpos-soa-service/.../UserStatusTaskServiceImpl.java:22` |
| `p2-newadmin-jpos-003` | add | 已新增 1 条 | 仅 1 条 pending_review 建议；未激活路由/能力/调用边 | source_backed | `newadmin.jpos:jpos-admin-web/.../InterfaceActivityActionApi.java:700`<br>`newsoa.jpos:jpos-soa-service/.../DouPoolExtensionApprovalInstanceUpdateImpl.java:119`<br>`jifen-soa:jifen-soa-rpc/.../LogOperateType.java:56` |
| `p2-newadmin-jpos-004` | add | 已新增 1 条 | 仅 1 条 pending_review 建议；未激活路由/能力/调用边 | source_backed | `newadmin.jpos:jpos-admin-service/.../TargetIssueApplyServiceImpl.java:123`<br>`newadmin.jpos:jpos-admin-web/.../TargetIssueActionApi.java:85` |
| `p2-newsoa-jpos-004` | add | 已新增 1 条 | 仅 1 条 pending_review 建议；未激活路由/能力/调用边 | source_backed | `newsoa.jpos:jpos-soa-service/.../TargetIssueAuditCallbackServiceImpl.java:56`<br>`newsoa.jpos:jpos-soa-service/.../TargetIssueTaskGenerateServiceImpl.java:62`<br>`newsoa.jpos:jpos-soa-service/.../TargetIssueReconcileServiceImpl.java:83` |
| `p2-newadmin-jpos-005` | add | 已新增 1 条 | 仅 1 条 pending_review 建议；未激活路由/能力/调用边 | source_backed | `newadmin.jpos:jpos-admin-web/.../ShieldActionApi.java:166`<br>`newadmin.jpos:jpos-admin-service/.../ShieldApprovalLogServiceImpl.java:57`<br>`newsoa.jpos:jpos-soa-service/.../ShieldApprovalLogTraceImpl.java:54` |

## 冲突与待核逐项处理（C-001~C-010）

以下均登记为 `open`。事实卡只承载最终代码可直接证明的现状；注释、历史设计、跨仓完整契约和线上启用状态不据此裁决。

| 冲突 | 仓库 | 代码现状/差异 | 本次处理 | 证据 |
|---|---|---|---|---|
| C-001 | fin-point-mall | 最终代码 supports 仅 JD_PAY_COUPON(28)，恢复按 txId 查执行计划与动作记录定位节点。 | 事实候选以最终代码为准；文档只作历史设计，不写 PAY_COUPON 已支持。 | `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/saga/recovery/waretype/JdPayCouponWareTypeRecoveryStrategy.java:51#最终 supports`<br>`fin-point-mall:doc/2026-09-04-Saga异常事务恢复分层策略系分.md:48#系分目标` |
| C-002 | fin-point-mall | 实际默认值为整数 3600，SQL 按 MINUTE 使用，即 3600 分钟，不是 1 小时。 | 候选事实写 3600 分钟；是否应改默认或注释不在只读任务中处理。 | `fin-point-mall:fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/ducc/gateway/impl/DuccGatewayImpl.java:704#getStuckDuration`<br>`fin-point-mall:fin-pointmall-infra-impl/src/main/resources/com/jd/fin/pointmall/infra/exchange/mapper/BusinessActivityMapper.xml:142#积压时长 SQL` |
| C-003 | fin-point-mall | 游标对象 lastId 实际填 bizId，SQL 同时间条件也比较 biz_id 而非 id；因此不能声称游标与排序字段完全一致。 | 只登记现状，不将“无重无漏”写成事实；建议后续代码评审补证/修复。 | `fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/service/ExchangeOrderRecoveryDomainService.java:103#跨库 nextCursor`<br>`fin-point-mall:fin-pointmall-infra-impl/src/main/resources/com/jd/fin/pointmall/infra/exchange/mapper/BusinessActivityMapper.xml:150#SQL 游标` |
| C-004 | newadmin.jpos | resolveTargetIssueDisableReason 实际只拒绝非进行中及 auditStatus 为空/审批中；未显式排除驳回等其他状态。 | 候选事实只写代码实际判断，不扩写为“所有非通过状态均拒绝”；驳回表现待产品/代码复核。 | `newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/common/activity/ActivityHelper.java:142#resolveTargetIssueDisableReason` |
| C-005 | marketingbeans, newadmin.jpos, newsoa.jpos | marketingbeans 改为 93 字符；newadmin 上传预检仍为 100 字符且模拟 target_award_/deduct_；newsoa 新批次实际 SN=activityId_applyNo_pin[_bill1][_bill2]。三者不是同一可合并阈值/格式。 | 各仓分别记事实，不自行统一；跨仓完整资金 SN 契约与预检是否覆盖派生后缀列为待核。 | `marketingbeans:marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/Constants.java:80#营销豆上限`<br>`newadmin.jpos:jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:20#admin 预检上限`<br>`newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:309#新批次 SN` |
| C-006 | newsoa.jpos | 最终 ETargetIssueApplyStatus.EXECUTABLE_VALUES 仅包含 WAIT_EXECUTE=1，SQL 按该集合扫描。 | 候选事实仅写 status=1，不保留 5 的历史口径。 | `newsoa.jpos:jpos-soa-domain/src/main/java/com/jd/jpos/domain/en/ETargetIssueApplyStatus.java:25#EXECUTABLE_VALUES`<br>`newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/TargetIssueTaskGenerateService.java:7#接口注释` |
| C-007 | newsoa.jpos | TargetIssueAuditCallbackServiceImpl 在批次 CAS 成功后明确调用 activityDao.updateAuditStatus。 | 以实际代码记录“成功后还更新活动主表审批状态”，并保留该内部矛盾供后续确认。 | `newsoa.jpos:jpos-soa-domain/src/main/java/com/jd/jpos/domain/en/ETargetIssueAuditStatus.java:8#枚举注释`<br>`newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:106#回调实现` |
| C-008 | newadmin.jpos, newsoa.jpos | newsoa JOB-1 生成任务时 context.targetType 固定 TargetType.AWARD，未见按 operateType 分支。 | 不得将本增量描述为扣除执行也已落地；扣除是否仅展示/是否后续实现列待核。 | `newadmin.jpos:jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/vo/targetissue/TargetIssueSubmitVO.java:72#TargetIssueSubmitVO.operateType`<br>`newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:248#任务 context` |
| C-009 | newsoa.jpos | spring-config-configuration-job.xml 中三个 ref 均为注释，不能仅凭 bean/cron 断言生产自动启用。 | 事实候选明确“任务已定义但清单未接入”；实际线上调度配置需外部核验。 | `newsoa.jpos:jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:32#任务生成与收口清单` |
| C-010 | newsoa.jpos | generateTasksForBatch 在查不到活动规则时直接记录错误并 return；该返回发生在 CAS 置执行中之后，未终止或回滚批次，不能声称该异常会自动完整恢复。 | 登记为待补证据/风险，不生成“异常自动终止”的事实。 | `newsoa.jpos:jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:171#generateTasksForBatch` |

## 实际文件

### System facts 正文（17 个）

- `applications/fin-point-mall/system_facts/business-rules.md`
- `applications/fin-point-mall/system_facts/capabilities.md`
- `applications/fin-point-mall/system_facts/common-risks.md`
- `applications/fin-point-mall/system_facts/events.md`
- `applications/jd-sep/system_facts/business-rules.md`
- `applications/jd-sep/system_facts/capabilities.md`
- `applications/jd-sep/system_facts/events.md`
- `applications/jifen-soa/system_facts/business-rules.md`
- `applications/jifen-soa/system_facts/data-model.md`
- `applications/jingbean_erp/system_facts/data-model.md`
- `applications/marketingbeans/system_facts/business-rules.md`
- `applications/newadmin.jpos/system_facts/business-rules.md`
- `applications/newadmin.jpos/system_facts/common-risks.md`
- `applications/newadmin.jpos/system_facts/data-model.md`
- `applications/newadmin.jpos/system_facts/events.md`
- `applications/newsoa.jpos/system_facts/business-rules.md`
- `applications/newsoa.jpos/system_facts/events.md`

### README 稳定 ID 索引（7 个）

- `applications/fin-point-mall/system_facts/README.md`
- `applications/jd-sep/system_facts/README.md`
- `applications/jifen-soa/system_facts/README.md`
- `applications/jingbean_erp/system_facts/README.md`
- `applications/marketingbeans/system_facts/README.md`
- `applications/newadmin.jpos/system_facts/README.md`
- `applications/newsoa.jpos/system_facts/README.md`

### 能力、进度与留痕

- `capability-map/p2-capability-inbox.yaml`
- `capability-map/capability-index.yaml`（仅 pending_review 建议）
- `docs/PROGRESS.md`
- `product-prd-framework/_meta/index.yaml`（仅刷新本次日期）
- `product-prd-framework/_meta/evolution-log.md`
- `product-prd-framework/_meta/conflicts.md`
- `docs/knowledge-updates/2026-12-07/jdknowledge-applied.md`（本文件）
- 派生索引：`knowledge/_index/cards.json` 已由构建脚本重建；该文件是 ignored 派生物。

## 验证

| 校验 | 实际结果 |
|---|---|
| 写入前 `bash hooks/verify-all.sh` | 18 通过 / 3 失败；建立无关失败基线。 |
| 写入后逐条 JSON 对账 | 57/57：48 add、7 update 均含新结论、commit、全部文件/行号/锚点及 2026-12-08；README 行数与日期一致；2 duplicate 原行不变。 |
| P2/P4 YAML 解析与去重 | inbox 共 31 条；本包 8/8 均存在且 ID 唯一；index 建议 8/8；7 个新 ID 均未进入 ready capabilities。 |
| `bash hooks/build-card-index.sh` | 通过且无 WARNING；1096 卡 = rule 442 + section 550。相对基线 1031 = 394 rule + 533 section，恰新增 48 rule + 17 section。 |
| 索引逐条复核 | 55 张新增/更新卡的索引路径、日期和正文归属均匹配；来源元数据未泄漏进摘要。 |
| `git diff --check`（本次范围） | 通过。 |
| 写入后 `bash hooks/verify-all.sh` | 18 通过 / 3 失败；通过项含索引零漂移、README↔正文锚点零漂移、卡片健康、YAML/JSON 合法与检索回归。失败项与基线完全相同。 |

### 已有无关失败（未为空刷通过而修改）

1. `freshness TTL(零超期)`：基线 457 条历史规则超 TTL；本次后 450 条，减少的 7 条正是本次更新卡。48 张新增卡均为新鲜日期。未对其余历史卡空刷 `last_verified`。
2. `24 skill frontmatter`：当前工作区 `engine/skills/` 下没有可匹配的 `SKILL.md`，与本次 system facts 写入无关。
3. `engine py 语法`：当前工作区缺少 `engine/run.py`、`nodes.py`、`graph_real.py`、`state.py`、`status.py`，与本次写入无关。

## 未决边界

- C-001~C-010 的文档/注释矛盾、跨仓完整资金 SN 契约、调度是否线上启用、审批状态矛盾、扣除执行缺口与恢复异常窗口仍待对应负责人或后续源码证据复核。
- 用豆/返豆屏蔽候选只覆盖申请与审批记录，实际屏蔽执行器未在本增量证明。
- `asset`、`asset-shop` 源码仍缺，继续保持 BLOCKED。
