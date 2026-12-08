# points-expire business-rules

> 每条规则锚点均来自 `~/jd-repos/points-expire` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [points-expire-R001] `UserExpireBeansDeductHandler.buildBalanceRequest`：扣过期豆前先构造普通豆余额查询请求，不能脱离余额校验(last_verified:2026-11-02)。
- [points-expire-R002] `UserExpireBeansDeductHandler.buildConsumeRequest`：过期扣减会构造普通豆消费请求，过期本质是账本扣减(last_verified:2026-11-02)。
- [points-expire-R003] `UserExpireBeansDeductHandler.updateUserYearBalance`：扣减后更新用户年度过期信息表(last_verified:2026-11-02)。
- [points-expire-R004] `UserExpireBeansDeductTaskServiceImpl.deductUserExpireBeansTask`：过期扣减通过线程池批量执行，PRD 需写批量与并发口径(last_verified:2026-11-02)。
- [points-expire-R005] `UserExpireBeansRetryDeductTaskServiceImpl.retryDeductUserExpireBeansTask`：失败过期扣减有重试任务，不能把首次失败当终态(last_verified:2026-11-02)。
- [points-expire-R006] `UserBalanceContrastTaskServiceImpl.contrastHandler`：存在余额数据比对任务，资损需求需写对账(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次5-points-expire]

- [points-expire-R007] `UserExpireBeansDeductHandler.deductUserExpireBeansHandler`:酒行积分过期按用户年度余额实体进入扣除处理，TRD样例限定pointsType=20038、site=470、tenantId=1024、过期年份为2023及以前(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.deductUserExpireBeansHandler,last_verified:2026-09-06)。
- [points-expire-R008] `UserExpireBeansDeductHandler.deductExpireBeans`:过期扣减受`isRealDeduct`开关控制，演练时只打印“模拟扣豆not real deduct”，正式打开后才调用账本扣减(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.deductExpireBeans,last_verified:2026-09-06)。
- [points-expire-R009] `UserExpireBeansDeductHandler.updateUserYearBalance`:过期扣减后需要回写用户年度余额处理状态，余额不足、扣减异常和正常扣减不能混为同一结果(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.updateUserYearBalance,last_verified:2026-09-06)。
- [points-expire-R010] `UserExpireBeansDeductHandler.contrastExpireBeans`:扣过期豆前可开启收支对账校验，发现普通豆支出流水已覆盖拟扣数量时不再重复扣减(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.contrastExpireBeans,last_verified:2026-09-06)。
- [points-expire-R011] `UserExpireBeansDeductHandler.buildConsumeRequest`:过期扣减请求由年度余额实体构造，必须带pin、accountNo、pointsType、site、tenantId和扣减金额(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.buildConsumeRequest,last_verified:2026-09-06)。
