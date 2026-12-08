# points-expire system_facts

> P2 已从 `~/jd-repos/points-expire` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `jobs`
- source_path: `~/jd-repos/points-expire`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次5-points-expire]

- TRD-批次5覆盖酒行积分过期扣除、PLUS过期通知、京豆过期推送优化和首航过期提醒，来源集中在C域8篇。
- TRD-2025-Q1酒行过期规则已在points-expire源码定位`UserExpireBeansDeductHandler`，其中模拟扣豆与真实扣豆由DUCC开关控制。
- TRD-2026-H1过期推送按设计/上线/功能点/推送失败合并，仅保留策略配置、标签命中、渠道推送和失败监控四类事实。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [points-expire-R001] | 扣过期豆前先构造普通豆余额查询请求，不能脱离余额校验 | business-rules.md#业务规则要点 | UserExpireBeansDeductHandler.buildBalanceRequest | 2026-11-02 |
| [points-expire-R002] | 过期扣减会构造普通豆消费请求，过期本质是账本扣减 | business-rules.md#业务规则要点 | UserExpireBeansDeductHandler.buildConsumeRequest | 2026-11-02 |
| [points-expire-R003] | 扣减后更新用户年度过期信息表 | business-rules.md#业务规则要点 | UserExpireBeansDeductHandler.updateUserYearBalance | 2026-11-02 |
| [points-expire-R004] | 过期扣减通过线程池批量执行，PRD 需写批量与并发口径 | business-rules.md#业务规则要点 | UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansTask | 2026-11-02 |
| [points-expire-R005] | 失败过期扣减有重试任务，不能把首次失败当终态 | business-rules.md#业务规则要点 | UserExpireBeansRetryDeductTaskServiceImpl.retryDeductUserExpireBeansTask | 2026-11-02 |
| [points-expire-R006] | 存在余额数据比对任务，资损需求需写对账 | business-rules.md#业务规则要点 | UserBalanceContrastTaskServiceImpl.contrastHandler | 2026-11-02 |
| [points-expire-R007] | 酒行积分过期按用户年度余额实体进入扣除处理，TRD样例限定pointsType=20038、site=470、tenantId=1024、过期年份为2023及以前 | business-rules.md#TRD-批次5-points-expire | UserExpireBeansDeductHandler.deductUserExpireBeansHandler | 2026-09-06 |
| [points-expire-R008] | 过期扣减受isRealDeduct开关控制，演练时只打印“模拟扣豆not real deduct”，正式打开后才调用账本扣减 | business-rules.md#TRD-批次5-points-expire | UserExpireBeansDeductHandler.deductExpireBeans | 2026-09-06 |
| [points-expire-R009] | 过期扣减后需要回写用户年度余额处理状态，余额不足、扣减异常和正常扣减不能混为同一结果 | business-rules.md#TRD-批次5-points-expire | UserExpireBeansDeductHandler.updateUserYearBalance | 2026-09-06 |
| [points-expire-R010] | 扣过期豆前可开启收支对账校验，发现普通豆支出流水已覆盖拟扣数量时不再重复扣减 | business-rules.md#TRD-批次5-points-expire | UserExpireBeansDeductHandler.contrastExpireBeans | 2026-09-06 |
| [points-expire-R011] | 过期扣减请求由年度余额实体构造，必须带pin、accountNo、pointsType、site、tenantId和扣减金额 | business-rules.md#TRD-批次5-points-expire | UserExpireBeansDeductHandler.buildConsumeRequest | 2026-09-06 |
| [E001] | UserYearBalanceEnums年度余额处理状态 | data-model.md#状态枚举 | UserYearBalanceEnums | 2026-11-02 |
| [E002] | PushTypeEnums通知类型 | data-model.md#状态枚举 | PushTypeEnums | 2026-11-02 |
| [E003] | PointsTypeEnums积分类型 | data-model.md#状态枚举 | PointsTypeEnums | 2026-11-02 |
| [E004] | MessagePushLogStatusEnums消息记录状态 | data-model.md#状态枚举 | MessagePushLogStatusEnums | 2026-11-02 |
