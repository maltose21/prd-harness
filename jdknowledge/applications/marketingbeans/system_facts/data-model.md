# marketingbeans data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- JposTransactionDetail/TransactionDetailDO：营销豆交易流水。
- MarketingCommonTaskDTO/MarketingRollbackConsumeTaskVo：营销豆异步任务。
- UserAccountsDO/UserMarketingBeanBalanceCheckDO：用户营销豆账户与余额核对。

## 状态/枚举

- [E001]DeductionTaskStatus：扣减/回滚任务状态 (last_verified:2026-11-02)。
- [E002]MarketingTaskTableEnum/[E003]MarketingTaskShadowTableEnum：任务分表与影子表 (last_verified:2026-11-02)。
- [E004]DetailTypeEnum/[E005]JposResultEn：流水类型和处理结果 (last_verified:2026-11-02)。
## [TRD-批次3-marketingbeans]

- `marketing_bean_detail.end_time`：退款退豆顺序优化使用营销豆明细到期时间做排序依据，TRD要求退款优先退有效期更长的批次(来源:TRD-2026-H2-18-退款退豆顺序优化)。
- `marketing_bean_detail.charge_back_status`：未全退明细以`charge_back_status != 2`筛选，分页退款/退货冲正不能重复处理已全退批次(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证MarketingBeanDetailMapper)。
- `RefundTaskRequest.applyRefundAmount`：退款任务以申请退款金额作为累加收尾目标，金额达到申请值后停止继续退还(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证SingleRefundTaskNewServiceImpl.calculateMarketingBeanExpiredAndIncomeAmount)。
- `ReverseMarketingExpiresDetailRequest.subOrderId`：逆向过期流水查询需要子单号、PIN和退款金额，子单找不到父单时返回失败(来源:TRD-2025-Q2-4-取消订单虚拟资产退回,代码已验证ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail)。
- `ReverseMarketingExpiresDetailResponse.expiredAmount/soonExpiredAmount`：接口区分已过期和即将过期营销豆金额，前台展示不得合并成单一“退豆金额”(来源:TRD-2025-Q2-4-取消订单虚拟资产退回,代码已验证ReverseMarketingExpireServiceImpl)。
- `MarketingBeanDetailVo.chargeBackAmount`：退款和退货冲正会维护已退金额，PRD需保留原交易号、beanId和退还进度(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证MarketingBeanDetailMapper)。

## [TRD-批次4-marketingbeans]

- TRD-2025-Q1-04数据事实：marketing_detail_task是扣豆时写入、worker处理后物理删除的任务表，日常数据量应保持很小。
- TRD-2025-Q1-04数据事实：user_statistics_00xx是用户用豆统计旁路表，日/月统计更新出现死锁时不等于主扣豆任务表失败。
- TRD-2025-Q4数据事实：marketing_bean_0006.balance在并发保护SQL中可能被CASE写入非法哨兵以触发回滚，不能被当成正常业务字段值。
- TRD-2026-H2-20数据事实：marketing_bean与marketing_bean_detail当前库保留窗口从13个月缩到12个月，历史库marketing_bean_back和marketing_bean_detail_back只写不删。
- TRD-2026-H2-20数据事实：迁移判定字段是marketing_bean.end_time，放量手册明确不是create_time。

## [TRD-批次5-marketingbeans]

- TRD-2026-H1-16过期推送策略数据至少包含人群标签、短信阈值、AI外呼阈值、触达渠道和最大提前天数。
- TRD-2025-Q4有效期处理中的资产账模型按用户资产账户/商家结算账户区分总余额、可用余额和冻结余额。
- TRD-2025-Q2-35用户收支统计唯一键由pin、accountNo、date、statType、pointsType、buId、tenantId组合，更新应优先走唯一键或id。

## [TRD-批次6-marketingbeans]

- `int_uservisibleinfo_0001`至`int_uservisibleinfo_0200`：app英文版新增语言表分片，用于保存`pin`、`TransactionCode`、`user_visible_info`、`language_type`和创建/更新时间，唯一键为`pin+TransactionCode+language_type`(来源:TRD-2025-Q3-1-app英文版其他资料,代码已验证TableGenerator)。
- `englishTemplate`：常用豆池文案以DUCC JSON配置承载固定文案、动态正则、英文模板和替换位数量，DB查询可通过常用豆池配置减少(来源:TRD-2025-Q3-1-app英文版操作流程,代码已验证EnglishMatchUtils)。
- TRD-2025-Q3-1常用豆池文案表列出豆池、流水条数、中文文案样例、英文文案和正则；需求调整文案时要同时维护中文样例与英文输出，不能只改查询接口(来源:TRD-2025-Q3-1-常用豆池文案,业务描述未代码确认)。
