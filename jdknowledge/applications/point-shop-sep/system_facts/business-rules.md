# point-shop-sep business-rules

> 每条规则锚点均来自 `~/jd-repos/point-shop-sep` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [point-shop-sep-R001] `ExportApiController.exchangeScore`：外部通兑接口可发起积分兑换(last_verified:2026-11-02)。
- [point-shop-sep-R002] `ExportApiController.queryUserInfoByPhoneNum`：兑鸥接口支持手机号查用户信息，隐私和授权需写清(last_verified:2026-11-02)。
- [point-shop-sep-R003] `ScoreExchangeProviderServiceImpl.exchangeOperateAsync`：通兑兑换存在异步操作和延迟订单处理(last_verified:2026-11-02)。
- [point-shop-sep-R004] `ScoreExchangeProviderServiceImpl.queryScoreExchangeList`：通兑单记录可查询(last_verified:2026-11-02)。
- [point-shop-sep-R005] `UserScoreProviderServiceImpl.queryUserScoreBalance`：用户积分余额通过 provider 查询(last_verified:2026-11-02)。
- [point-shop-sep-R006] `ScoreOperateRpcServiceImpl.rollBackScore`：积分回滚按操作类型区分扣减和增加(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
## [TRD-批次1-point-shop-sep]

- [point-shop-sep-R007] `ExportApiController.exchangeScore`:外部通兑/京豆商城接入方可发起积分兑换，PRD需写清调用方、业务类型和兑换结果查询方式(来源:TRD-2026-H1-1-京豆商城设计,代码已验证ExportApiController.exchangeScore；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R008] `ScoreOperateRpcServiceImpl.rollBackScore`:积分扣减回滚按业务参数执行，迁移新架构时必须保留扣减失败/取消场景的回滚路径(来源:TRD-2026-H2-3-汪贝古井贡酒迁移,代码已验证ScoreOperateRpcServiceImpl.rollBackScore；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R009] `UserScoreProviderServiceImpl.queryUserScoreBalance`:汪贝、古井贡酒店铺迁移新架构后需支持查询积分余额(来源:TRD-2026-H2-3-汪贝古井贡酒迁移,代码已验证UserScoreProviderServiceImpl.queryUserScoreBalance；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R010] `ScoreExchangeProviderServiceImpl.exchangeOperateAsync`:通兑兑换存在异步操作，PRD不可承诺所有兑换同步完成(来源:TRD-2025-Q3-7-积分商城重构订单日志接口,代码已验证ScoreExchangeProviderServiceImpl.exchangeOperateAsync；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R011] `ScoreExchangeProviderServiceImpl.queryScoreExchangeList`:新架构订单日志/兑换记录查询需支持分页查询兑换记录(来源:TRD-2025-Q3-7-新架构订单日志查询接口文档,代码已验证ScoreExchangeProviderServiceImpl.queryScoreExchangeList；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R012] `ExportApiController.queryUserInfoByPhoneNum`:异业手机号模式涉及手机号查用户能力，必须写明授权、脱敏和失败处理(来源:TRD-2026-H2-15-异业手机号模式,代码已验证ExportApiController.queryUserInfoByPhoneNum；与现有同名锚点重复，本次补充TRD出处,last_verified:2026-09-06)。
- [point-shop-sep-R013] `ScorePointsParam.rollbackSecondBusinessId`:积分回滚参数包含第二业务单号，跨系统回滚需保证业务单号可追溯(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScorePointsParam.rollbackSecondBusinessId,last_verified:2026-09-06)。
- [point-shop-sep-R014] `ScoreChannelServiceImpl`:积分渠道管理支撑通兑平台按渠道/积分池区分业务，PRD需写明渠道归属(来源:TRD-2025-Q3-7-积分商城重构系分,代码已验证ScoreChannelServiceImpl,last_verified:2026-09-06)。
- [point-shop-sep-R015] `ScorePoolProviderServiceImpl`:积分池充值/扣减类需求需说明积分池余额、冻结或对账影响(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证ScorePoolProviderServiceImpl,last_verified:2026-09-06)。
- [point-shop-sep-R016] `PointsBeanFactory`:外部积分供应商适配按pointsType、site、tenantId和businessGroup构造，缺配置会抛业务异常(来源:TRD-2025-Q4-积分商城异业迁移新架构,代码已验证PointsBeanFactory,last_verified:2026-09-06)。
- [point-shop-sep-R017] (已被TRD-2025-Q3-7-新架构订单日志查询接口文档覆盖，历史版本见TRD-2025-Q4-兑换虚拟组套系分；不重复写同名`ScoreExchangeProviderServiceImpl.queryScoreExchangeList`规则,last_verified:2026-09-06)。
- [point-shop-sep-R018] (已被TRD-2026-H2-3-汪贝古井贡酒迁移覆盖，历史版本见TRD-2025-Q4-更新库存幂等问题修复；不重复写同名`ScoreOperateRpcServiceImpl.rollBackScore`规则,last_verified:2026-09-06)。

## [代码同步2026-11-point-shop-sep]

- [point-shop-sep-R019] `ScoreOperateParam.expireDate`：积分增减接口入参新增可选过期日期字段，格式为年-月-日（yyyy-MM-dd），发放积分时调用方可借此指定积分过期时间；字段未传时按积分中台默认效期规则处理，存量调用不受影响(last_verified:2026-11-02)。
- [point-shop-sep-R020] `PointsScoreSupplier.buildOperateJPeasRequest`：过期日期仅对积分中台（京豆）增减链路生效，积分中台供应商链路与积分中台渠道链路都只在调用方传了日期时才透传给积分中台；积分回滚不支持指定过期日期，CRM/JSF/HTTP/万家等其他积分供应商也未接入该字段，PRD 涉及这些渠道时不得承诺可指定过期时间(last_verified:2026-11-02)。
