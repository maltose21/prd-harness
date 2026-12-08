# point-shop-sep system_facts

> P2 已从 `~/jd-repos/point-shop-sep` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `mall`
- source_path: `~/jd-repos/point-shop-sep`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`
## [TRD-批次1-point-shop-sep]

- TRD批次1覆盖point-shop-sep在京豆商城新架构、通兑平台、外部积分适配、积分扣减/回滚和汪贝/古井贡酒迁移中的事实（来源:TRD-批次1-KL-54篇）。
- 本仓仅写“通兑平台/外部积分/积分账户适配”事实，不把fin-point-mall的C端订单执行和jd-sep的后台配置写成本仓职责（来源:TRD-2026-H2-3-汪贝古井贡酒迁移）。
- 2025及以前的通兑与重构事实优先使用当前源码中`ExportApiController`、`ScoreExchangeProviderServiceImpl`、`ScoreOperateRpcServiceImpl`等锚点验证（来源:TRD-批次1-老TRD验证）。
- 涉及plus权益、京豆通、外部积分兑换京豆的事实只描述本仓提供的积分兑换/回滚/查询能力边界（来源:TRD-2026-H1-1-京豆商城设计）。
- 未定位源码锚点的历史类名不写入正文，已在报告中列为过期未写入（来源:TRD-批次1-验收报告）。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [point-shop-sep-R001] | 外部通兑接口可发起积分兑换 | business-rules.md#业务规则要点 | ExportApiController.exchangeScore | 2026-11-02 |
| [point-shop-sep-R002] | 兑鸥接口支持手机号查用户信息，隐私和授权需写清 | business-rules.md#业务规则要点 | ExportApiController.queryUserInfoByPhoneNum | 2026-11-02 |
| [point-shop-sep-R003] | 通兑兑换存在异步操作和延迟订单处理 | business-rules.md#业务规则要点 | ScoreExchangeProviderServiceImpl.exchangeOperateAsync | 2026-11-02 |
| [point-shop-sep-R004] | 通兑单记录可查询 | business-rules.md#业务规则要点 | ScoreExchangeProviderServiceImpl.queryScoreExchangeList | 2026-11-02 |
| [point-shop-sep-R005] | 用户积分余额通过 provider 查询 | business-rules.md#业务规则要点 | UserScoreProviderServiceImpl.queryUserScoreBalance | 2026-11-02 |
| [point-shop-sep-R006] | 积分回滚按操作类型区分扣减和增加 | business-rules.md#业务规则要点 | ScoreOperateRpcServiceImpl.rollBackScore | 2026-11-02 |
| [point-shop-sep-R007] | 外部通兑/京豆商城接入方可发起积分兑换，PRD需写清调用方、业务类型和兑换结果查询方式 | business-rules.md#TRD-批次1-point-shop-sep | ExportApiController.exchangeScore | 2026-09-06 |
| [point-shop-sep-R008] | 积分扣减回滚按业务参数执行，迁移新架构时必须保留扣减失败/取消场景的回滚路径 | business-rules.md#TRD-批次1-point-shop-sep | ScoreOperateRpcServiceImpl.rollBackScore | 2026-09-06 |
| [point-shop-sep-R009] | 汪贝、古井贡酒店铺迁移新架构后需支持查询积分余额 | business-rules.md#TRD-批次1-point-shop-sep | UserScoreProviderServiceImpl.queryUserScoreBalance | 2026-09-06 |
| [point-shop-sep-R010] | 通兑兑换存在异步操作，PRD不可承诺所有兑换同步完成 | business-rules.md#TRD-批次1-point-shop-sep | ScoreExchangeProviderServiceImpl.exchangeOperateAsync | 2026-09-06 |
| [point-shop-sep-R011] | 新架构订单日志/兑换记录查询需支持分页查询兑换记录 | business-rules.md#TRD-批次1-point-shop-sep | ScoreExchangeProviderServiceImpl.queryScoreExchangeList | 2026-09-06 |
| [point-shop-sep-R012] | 异业手机号模式涉及手机号查用户能力，必须写明授权、脱敏和失败处理 | business-rules.md#TRD-批次1-point-shop-sep | ExportApiController.queryUserInfoByPhoneNum | 2026-09-06 |
| [point-shop-sep-R013] | 积分回滚参数包含第二业务单号，跨系统回滚需保证业务单号可追溯 | business-rules.md#TRD-批次1-point-shop-sep | ScorePointsParam.rollbackSecondBusinessId | 2026-09-06 |
| [point-shop-sep-R014] | 积分渠道管理支撑通兑平台按渠道/积分池区分业务，PRD需写明渠道归属 | business-rules.md#TRD-批次1-point-shop-sep | ScoreChannelServiceImpl | 2026-09-06 |
| [point-shop-sep-R015] | 积分池充值/扣减类需求需说明积分池余额、冻结或对账影响 | business-rules.md#TRD-批次1-point-shop-sep | ScorePoolProviderServiceImpl | 2026-09-06 |
| [point-shop-sep-R016] | 外部积分供应商适配按pointsType、site、tenantId和businessGroup构造，缺配置会抛业务异常 | business-rules.md#TRD-批次1-point-shop-sep | PointsBeanFactory | 2026-09-06 |
| [point-shop-sep-R017] | (已被TRD-2025-Q3-7-新架构订单日志查询接口文档覆盖，历史版本见TRD-2025-Q | business-rules.md#TRD-批次1-point-shop-sep | [无代码锚点,业务规则] | 2026-09-06 |
| [point-shop-sep-R018] | (已被TRD-2026-H2-3-汪贝古井贡酒迁移覆盖，历史版本见TRD-2025-Q4-更新库 | business-rules.md#TRD-批次1-point-shop-sep | [无代码锚点,业务规则] | 2026-09-06 |
| [point-shop-sep-R019] | 积分增减入参新增可选过期日期字段（yyyy-MM-dd），未传走中台默认效期 | business-rules.md#代码同步2026-11-point-shop-sep | ScoreOperateParam.expireDate | 2026-11-02 |
| [point-shop-sep-R020] | 过期日期仅积分中台链路非空时透传，回滚与其他供应商不支持 | business-rules.md#代码同步2026-11-point-shop-sep | PointsScoreSupplier.buildOperateJPeasRequest | 2026-11-02 |
| [E001] | ResultCodeEnum业务返回码 | data-model.md#状态枚举 | ResultCodeEnum | 2026-11-02 |
| [E002] | BusinessResultCode业务返回码 | data-model.md#状态枚举 | BusinessResultCode | 2026-11-02 |
| [E003] | ScoreOperateTypeEnum1-扣减、2-增加等操作类型 | data-model.md#状态枚举 | ScoreOperateTypeEnum | 2026-11-02 |
